"""Hybrid mission generation engine: local Ollama LLM + procedural fallback.

Architecture:
- Primary engine (when `GENERATION_MODE=hybrid`): local Ollama `/api/chat`
  producing Pydantic-validated structured JSON using `qwen3:8b`.
- Fallback engine: existing `ContextAwareMissionEngine` using 48 coherent
  scenarios with permanent titles and unused-first LRU tracking.
- Duplicate detection compares normalized body content (overview, objectives,
  challenges, plot twist, success criteria)—ignoring titles, IDs, timestamps,
  and punctuation—and checks token Jaccard similarity to catch near-duplicates.
"""

from __future__ import annotations

import hashlib
import random
import re
import threading
from collections import deque
from datetime import datetime, timezone
from typing import Literal, Protocol, Sequence
from uuid import uuid4

from pydantic import ValidationError

from app.config import (
    DIFFICULTY_BY_LEVEL,
    GENERATION_MAX_RETRIES,
    GENERATION_MODE,
    LLM_MAX_ATTEMPTS,
    THEME_BY_ID,
    DifficultySpec,
    ThemeSpec,
)
from app.data.templates import ScenarioDict, THEME_SCENARIOS
from app.ollama_client import (
    OllamaClient,
    OllamaResponseError,
    OllamaUnavailableError,
)
from app.prompts import build_mission_messages
from app.schemas import (
    MissionContent,
    normalize_and_validate_theme,
    validate_difficulty,
    validate_matches_request,
)

GenerationSource = Literal["llm", "procedural"]

_NON_WORD_RE = re.compile(r"[^a-z0-9\s]+")
_WHITESPACE_RE = re.compile(r"\s+")
_STOPWORDS = frozenset(
    {
        "the", "and", "for", "with", "that", "this", "from", "into", "your",
        "their", "must", "will", "have", "been", "are", "was", "were", "before",
        "after", "over", "under", "through", "while", "when", "they", "them",
        "all", "one", "two", "its", "not", "can", "may", "but", "only", "also",
    }
)
_SIMILARITY_THRESHOLD = 0.78


class MissionGenerationError(RuntimeError):
    """Raised when an injected engine fails or cannot produce a valid unique mission."""


class MissionEngine(Protocol):
    """Contract implemented by a mission candidate engine."""

    def create_candidate(
        self,
        theme_id: str,
        difficulty: int,
        recent_missions: Sequence[dict[str, object]],
        attempt: int,
    ) -> dict[str, object]:
        """Produce one structured mission candidate dict."""


def _count_words(mission: MissionContent) -> int:
    """Word count across the player-facing mission brief fields."""
    parts = [
        mission.mission_title,
        mission.mission_location,
        mission.mission_overview,
        mission.primary_objective,
        *mission.secondary_objectives,
        *mission.challenges,
        mission.plot_twist,
        mission.success_criteria,
    ]
    return len(" ".join(parts).split())


def _normalize_text(text: str) -> str:
    """Lowercase, strip punctuation, and collapse whitespace."""
    cleaned = _NON_WORD_RE.sub(" ", text.lower())
    return _WHITESPACE_RE.sub(" ", cleaned).strip()


def _content_body_text(
    overview: str,
    primary_objective: str,
    secondary_objectives: Sequence[str],
    challenges: Sequence[str],
    plot_twist: str,
    success_criteria: str,
) -> str:
    """Combine semantic story fields, intentionally excluding title/ID/timestamp."""
    return _normalize_text(
        " ".join(
            [
                overview,
                primary_objective,
                *secondary_objectives,
                *challenges,
                plot_twist,
                success_criteria,
            ]
        )
    )


def content_signature(mission: MissionContent) -> str:
    """Return a SHA-256 fingerprint of normalized mission body content."""
    normalized = _content_body_text(
        overview=mission.mission_overview,
        primary_objective=mission.primary_objective,
        secondary_objectives=mission.secondary_objectives,
        challenges=mission.challenges,
        plot_twist=mission.plot_twist,
        success_criteria=mission.success_criteria,
    )
    return hashlib.sha256(normalized.encode("utf-8")).hexdigest()


def _content_tokens(normalized_text: str) -> frozenset[str]:
    return frozenset(
        token
        for token in normalized_text.split()
        if len(token) > 2 and token not in _STOPWORDS
    )


def _jaccard_similarity(tokens_a: frozenset[str], tokens_b: frozenset[str]) -> float:
    if not tokens_a or not tokens_b:
        return 0.0
    intersection = len(tokens_a & tokens_b)
    union = len(tokens_a | tokens_b)
    return intersection / union if union else 0.0


def _body_from_mapping(item: dict[str, object]) -> str:
    return _content_body_text(
        overview=str(item.get("mission_overview", "")),
        primary_objective=str(item.get("primary_objective", "")),
        secondary_objectives=[str(x) for x in (item.get("secondary_objectives") or ()) if isinstance(x, str)],
        challenges=[str(x) for x in (item.get("challenges") or ()) if isinstance(x, str)],
        plot_twist=str(item.get("plot_twist", "")),
        success_criteria=str(item.get("success_criteria", "")),
    )


def is_duplicate_content(
    candidate: MissionContent,
    recent_missions: Sequence[dict[str, object]],
    seen_hashes: set[str],
    seen_token_sets: Sequence[frozenset[str]],
    similarity_threshold: float = _SIMILARITY_THRESHOLD,
) -> bool:
    """Detect exact or near-duplicate mission content regardless of title/ID/timestamp."""
    norm_text = _content_body_text(
        overview=candidate.mission_overview,
        primary_objective=candidate.primary_objective,
        secondary_objectives=candidate.secondary_objectives,
        challenges=candidate.challenges,
        plot_twist=candidate.plot_twist,
        success_criteria=candidate.success_criteria,
    )
    digest = hashlib.sha256(norm_text.encode("utf-8")).hexdigest()
    if digest in seen_hashes:
        return True

    cand_tokens = _content_tokens(norm_text)
    for prior_tokens in seen_token_sets:
        if _jaccard_similarity(cand_tokens, prior_tokens) >= similarity_threshold:
            return True

    for existing in recent_missions:
        existing_norm = _body_from_mapping(existing)
        if not existing_norm:
            continue
        if hashlib.sha256(existing_norm.encode("utf-8")).hexdigest() == digest:
            return True
        if _jaccard_similarity(cand_tokens, _content_tokens(existing_norm)) >= similarity_threshold:
            return True

    return False


class ScenarioTracker:
    """Tracks used scenario IDs and twist variations for the procedural fallback."""

    def __init__(self) -> None:
        self._scenario_order: dict[tuple[str, int], deque[str]] = {}
        self._used_twists: dict[tuple[str, int, str], set[int]] = {}
        self._lock = threading.Lock()

    def reset(self) -> None:
        with self._lock:
            self._scenario_order.clear()
            self._used_twists.clear()

    def select_scenario(
        self,
        theme_id: str,
        difficulty: int,
        scenarios: Sequence[ScenarioDict],
        rng: random.Random,
        avoid_ids: set[str],
    ) -> ScenarioDict:
        """Pick an unused scenario first; otherwise reuse least-recently-used."""
        bucket_key = (theme_id, difficulty)
        with self._lock:
            order = self._scenario_order.setdefault(bucket_key, deque())
            used_set = set(order)

            unused = [
                sc
                for sc in scenarios
                if sc["id"] not in used_set and sc["id"] not in avoid_ids
            ]
            if unused:
                chosen = rng.choice(unused)
            else:
                remaining_unused = [sc for sc in scenarios if sc["id"] not in used_set]
                if remaining_unused:
                    chosen = rng.choice(remaining_unused)
                else:
                    by_id = {sc["id"]: sc for sc in scenarios}
                    ordered_candidates = [
                        sid for sid in order if sid in by_id and sid not in avoid_ids
                    ]
                    chosen_id = (
                        ordered_candidates[0]
                        if ordered_candidates
                        else (order[0] if order else scenarios[0]["id"])
                    )
                    chosen = by_id[chosen_id]

            chosen_id = str(chosen["id"])
            if chosen_id in order:
                order.remove(chosen_id)
            order.append(chosen_id)
            return chosen

    def choose_twist_index(
        self,
        theme_id: str,
        difficulty: int,
        scenario_id: str,
        twist_count: int,
        rng: random.Random,
    ) -> int:
        """Prefer unused plot twists on controlled scenario reuse."""
        key = (theme_id, difficulty, scenario_id)
        with self._lock:
            used = self._used_twists.setdefault(key, set())
            unused = [idx for idx in range(twist_count) if idx not in used]
            if unused:
                chosen = rng.choice(unused)
            else:
                used.clear()
                chosen = rng.randrange(twist_count)
            used.add(chosen)
            return chosen

    def used_scenario_ids(self, theme_id: str, difficulty: int) -> list[str]:
        with self._lock:
            return list(self._scenario_order.get((theme_id, difficulty), ()))


def _select_compatible_challenges(
    scenario: ScenarioDict,
    tier: str,
    count: int,
    rng: random.Random,
) -> list[str]:
    """Select obstacles matching the scenario and requested difficulty tier."""
    challenge_map: dict[str, list[str]] = scenario["challenges"]
    primary_pool = list(challenge_map.get(tier, ()))

    selected: list[str] = []
    if primary_pool:
        take = min(count, len(primary_pool))
        selected.extend(rng.sample(primary_pool, k=take))

    if len(selected) < count:
        fallback_order = (
            ("moderate", "complex")
            if tier == "simple"
            else ("complex", "simple")
            if tier == "moderate"
            else ("moderate", "simple")
        )
        for alt_tier in fallback_order:
            extras = [
                item
                for item in challenge_map.get(alt_tier, ())
                if item not in selected
            ]
            while extras and len(selected) < count:
                pick = rng.choice(extras)
                extras.remove(pick)
                selected.append(pick)
            if len(selected) >= count:
                break

    return selected


def build_mission_overview(
    scenario: ScenarioDict,
    diff_spec: DifficultySpec,
) -> str:
    """Combine the scenario's core situation with difficulty-appropriate stakes."""
    core = str(scenario["overview_core"]).strip()
    if diff_spec.level == 1:
        return f"{core} {diff_spec.stakes_note}"
    return f"{core} {diff_spec.stakes_note} {diff_spec.pressure_note}"


def build_mission_from_scenario(
    scenario: ScenarioDict,
    theme_spec: ThemeSpec,
    diff_spec: DifficultySpec,
    twist_index: int,
    rng: random.Random,
) -> dict[str, object]:
    """Construct all 10 mission fields from one coherent scenario.

    Every core scenario keeps one permanent title (no artificial directive numbers).
    """
    tier = diff_spec.complexity_tier
    permanent_title = str(scenario["titles"][0])
    twists: list[str] = scenario["twists"][tier]
    secondary_pool: list[str] = scenario["secondary_objectives"]

    secondary_count = min(diff_spec.secondary_count, len(secondary_pool))
    secondary_objectives = rng.sample(list(secondary_pool), k=secondary_count)
    challenges = _select_compatible_challenges(
        scenario=scenario,
        tier=tier,
        count=diff_spec.challenge_count,
        rng=rng,
    )

    return {
        "scenario_id": scenario["id"],
        "mission_title": permanent_title,
        "mission_theme": theme_spec.name,
        "difficulty_level": diff_spec.level,
        "mission_location": scenario["location"],
        "mission_overview": build_mission_overview(scenario, diff_spec),
        "primary_objective": scenario["primary_objective"],
        "secondary_objectives": secondary_objectives,
        "challenges": challenges,
        "plot_twist": twists[twist_index % len(twists)],
        "success_criteria": scenario["success_criteria"],
    }


class ContextAwareMissionEngine:
    """Offline procedural fallback engine keeping every mission internally coherent."""

    def __init__(self, seed: int | None = None) -> None:
        self._rng = random.Random(seed)
        self._tracker = ScenarioTracker()
        self._lock = threading.Lock()

    def reset_tracking(self) -> None:
        self._tracker.reset()

    def used_scenario_ids(self, theme_id: str, difficulty: int) -> list[str]:
        return self._tracker.used_scenario_ids(theme_id, difficulty)

    def create_candidate(
        self,
        theme_id: str,
        difficulty: int,
        recent_missions: Sequence[dict[str, object]],
        attempt: int,
    ) -> dict[str, object]:
        theme_spec = THEME_BY_ID[theme_id]
        diff_spec = DIFFICULTY_BY_LEVEL[difficulty]
        scenarios = THEME_SCENARIOS[theme_id]

        avoid_ids = {
            str(item.get("scenario_id", ""))
            for item in recent_missions
            if item.get("theme_id") == theme_id
            and item.get("difficulty_level") == difficulty
        }

        with self._lock:
            scenario = self._tracker.select_scenario(
                theme_id=theme_id,
                difficulty=difficulty,
                scenarios=scenarios,
                rng=self._rng,
                avoid_ids=avoid_ids,
            )
            twist_count = len(scenario["twists"][diff_spec.complexity_tier])
            twist_idx = self._tracker.choose_twist_index(
                theme_id=theme_id,
                difficulty=difficulty,
                scenario_id=str(scenario["id"]),
                twist_count=twist_count,
                rng=self._rng,
            )
            return build_mission_from_scenario(
                scenario=scenario,
                theme_spec=theme_spec,
                diff_spec=diff_spec,
                twist_index=twist_idx,
                rng=self._rng,
            )


def _finalize_mission(
    content: MissionContent,
    theme_id: str,
    diff_spec: DifficultySpec,
    generation_source: GenerationSource,
    scenario_id: str = "",
    fallback_reason: str | None = None,
) -> dict[str, object]:
    """Assemble final backend-owned record metadata (LLM never controls IDs/dates)."""
    payload = content.model_dump()
    payload.update(
        {
            "id": uuid4().hex[:12],
            "theme_id": theme_id,
            "scenario_id": scenario_id,
            "difficulty_label": diff_spec.label,
            "word_count": _count_words(content),
            "generation_source": generation_source,
            "fallback_reason": fallback_reason,
            "created_at": datetime.now(timezone.utc).isoformat(),
        }
    )
    return payload


class MissionGenerator:
    """Hybrid mission generator: Ollama primary + procedural fallback.

    Pass `engine=...` directly in unit tests to isolate custom/mocked engines.
    """

    def __init__(
        self,
        engine: MissionEngine | None = None,
        ollama_client: OllamaClient | None = None,
        fallback_engine: ContextAwareMissionEngine | None = None,
        mode: str | None = None,
        llm_max_attempts: int = LLM_MAX_ATTEMPTS,
        max_retries: int = GENERATION_MAX_RETRIES,
        seed: int | None = None,
    ) -> None:
        self._explicit_engine = engine
        self._fallback_engine = fallback_engine or ContextAwareMissionEngine(seed=seed)
        self._mode = (mode or GENERATION_MODE).lower()
        if self._mode not in {"hybrid", "procedural"}:
            self._mode = "hybrid"
        self._ollama_client = ollama_client if ollama_client is not None else (
            OllamaClient() if (engine is None and self._mode == "hybrid") else None
        )
        self._llm_max_attempts = max(1, llm_max_attempts)
        self._max_retries = max(1, max_retries)
        self._seen_hashes: set[str] = set()
        self._seen_tokens: list[frozenset[str]] = []
        self._lock = threading.Lock()

    @property
    def mode(self) -> str:
        return "procedural" if self._explicit_engine is not None else self._mode

    @property
    def llm_model(self) -> str:
        if self._ollama_client is not None and self.mode == "hybrid":
            return self._ollama_client.model
        return ""

    def reset_history(self) -> None:
        """Clear duplicate tracking and fallback scenario state (useful in tests)."""
        with self._lock:
            self._seen_hashes.clear()
            self._seen_tokens.clear()
        if hasattr(self._fallback_engine, "reset_tracking"):
            self._fallback_engine.reset_tracking()
        if self._explicit_engine is not None and hasattr(self._explicit_engine, "reset_tracking"):
            self._explicit_engine.reset_tracking()  # type: ignore[attr-defined]

    def _record_signature(self, content: MissionContent) -> None:
        norm = _content_body_text(
            overview=content.mission_overview,
            primary_objective=content.primary_objective,
            secondary_objectives=content.secondary_objectives,
            challenges=content.challenges,
            plot_twist=content.plot_twist,
            success_criteria=content.success_criteria,
        )
        digest = hashlib.sha256(norm.encode("utf-8")).hexdigest()
        tokens = _content_tokens(norm)
        with self._lock:
            self._seen_hashes.add(digest)
            self._seen_tokens.append(tokens)

    def _try_record_unique(
        self,
        content: MissionContent,
        context: Sequence[dict[str, object]],
    ) -> bool:
        """Atomically verify uniqueness and register content signature."""
        norm = _content_body_text(
            overview=content.mission_overview,
            primary_objective=content.primary_objective,
            secondary_objectives=content.secondary_objectives,
            challenges=content.challenges,
            plot_twist=content.plot_twist,
            success_criteria=content.success_criteria,
        )
        digest = hashlib.sha256(norm.encode("utf-8")).hexdigest()
        tokens = _content_tokens(norm)
        with self._lock:
            if is_duplicate_content(
                candidate=content,
                recent_missions=context,
                seen_hashes=self._seen_hashes,
                seen_token_sets=self._seen_tokens,
            ):
                return False
            self._seen_hashes.add(digest)
            self._seen_tokens.append(tokens)
            return True

    def _try_ollama(
        self,
        theme_spec: ThemeSpec,
        diff_spec: DifficultySpec,
        context: Sequence[dict[str, object]],
    ) -> tuple[dict[str, object] | None, str | None]:
        """Attempt bounded Ollama generation; never retry unavailable/timed-out server."""
        if self._ollama_client is None:
            return None, "Local Ollama client is not configured; used offline fallback."

        schema = MissionContent.model_json_schema()
        avoid_note: str | None = None
        last_reason = "Local AI model did not return a valid unique mission."

        for _ in range(self._llm_max_attempts):
            messages = build_mission_messages(
                theme_spec=theme_spec,
                diff_spec=diff_spec,
                recent_missions=context,
                avoid_note=avoid_note,
            )
            try:
                raw = self._ollama_client.chat_json(messages=messages, json_schema=schema)
            except OllamaUnavailableError as exc:
                # Server down, model missing, or timeout: abort immediately without retry.
                return None, f"{exc} Generated with the offline procedural fallback."
            except OllamaResponseError as exc:
                last_reason = f"{exc} Generated with the offline procedural fallback."
                avoid_note = "Return a complete, valid JSON object matching every required field."
                continue

            try:
                content = MissionContent.model_validate(raw)
                validate_matches_request(
                    content=content,
                    expected_theme_name=theme_spec.name,
                    expected_difficulty=diff_spec.level,
                )
            except (ValidationError, ValueError) as exc:
                last_reason = (
                    "Local AI output failed validation checks; "
                    "generated with the offline procedural fallback."
                )
                avoid_note = (
                    f"Previous output was invalid ({str(exc)[:140]}). "
                    f'Set mission_theme to "{theme_spec.name}", difficulty_level to {diff_spec.level}, '
                    f"include exactly {diff_spec.secondary_count} secondary_objectives and "
                    f"{diff_spec.challenge_count} challenges."
                )
                continue

            if not self._try_record_unique(content, context):
                last_reason = (
                    "Local AI repeated an existing storyline; "
                    "generated with the offline procedural fallback."
                )
                avoid_note = (
                    "Your previous draft repeated an earlier storyline. "
                    "Invent a completely different location, cast, incident, objectives, and twist."
                )
                continue

            return (
                _finalize_mission(
                    content=content,
                    theme_id=theme_spec.id,
                    diff_spec=diff_spec,
                    generation_source="llm",
                    scenario_id="",
                    fallback_reason=None,
                ),
                None,
            )

        return None, last_reason

    def _run_procedural(
        self,
        theme_spec: ThemeSpec,
        diff_spec: DifficultySpec,
        context: Sequence[dict[str, object]],
        fallback_reason: str | None = None,
    ) -> dict[str, object]:
        """Run the context-aware procedural engine with controlled reuse on exhaustion."""
        fallback_payload: dict[str, object] | None = None
        fallback_content: MissionContent | None = None

        for attempt in range(self._max_retries):
            raw = self._fallback_engine.create_candidate(
                theme_id=theme_spec.id,
                difficulty=diff_spec.level,
                recent_missions=context,
                attempt=attempt,
            )
            content = MissionContent.model_validate(raw)
            validate_matches_request(
                content=content,
                expected_theme_name=theme_spec.name,
                expected_difficulty=diff_spec.level,
            )
            payload = _finalize_mission(
                content=content,
                theme_id=theme_spec.id,
                diff_spec=diff_spec,
                generation_source="procedural",
                scenario_id=str(raw.get("scenario_id", "")),
                fallback_reason=fallback_reason,
            )
            fallback_payload = payload
            fallback_content = content

            if self._try_record_unique(content, context):
                return payload

        assert fallback_payload is not None and fallback_content is not None
        self._record_signature(fallback_content)
        return fallback_payload

    def _run_explicit_engine(
        self,
        theme_spec: ThemeSpec,
        diff_spec: DifficultySpec,
        context: Sequence[dict[str, object]],
    ) -> dict[str, object]:
        """Support direct custom/mocked engine injection used in unit tests."""
        assert self._explicit_engine is not None
        last_error: str | None = None

        for attempt in range(self._max_retries):
            try:
                raw = self._explicit_engine.create_candidate(
                    theme_id=theme_spec.id,
                    difficulty=diff_spec.level,
                    recent_missions=context,
                    attempt=attempt,
                )
            except Exception as exc:
                raise MissionGenerationError(
                    "Mission generation failed unexpectedly. Please try again."
                ) from exc

            try:
                content = MissionContent.model_validate(raw)
                validate_matches_request(
                    content=content,
                    expected_theme_name=theme_spec.name,
                    expected_difficulty=diff_spec.level,
                )
            except (ValidationError, ValueError):
                last_error = "Generated mission output was incomplete or invalid."
                continue

            if not self._try_record_unique(content, context):
                last_error = "Generated mission duplicated a previous brief."
                continue

            return _finalize_mission(
                content=content,
                theme_id=theme_spec.id,
                diff_spec=diff_spec,
                generation_source="procedural",
                scenario_id=str(raw.get("scenario_id", "")),
                fallback_reason=None,
            )

        raise MissionGenerationError(
            last_error or "Could not generate a unique mission after multiple attempts."
        )

    def generate(
        self,
        theme: str,
        difficulty: int,
        recent_missions: Sequence[dict[str, object]] | None = None,
    ) -> dict[str, object]:
        """Generate and return a validated mission brief using hybrid architecture."""
        theme_id = normalize_and_validate_theme(theme)
        valid_difficulty = validate_difficulty(difficulty)
        theme_spec = THEME_BY_ID[theme_id]
        diff_spec = DIFFICULTY_BY_LEVEL[valid_difficulty]
        context = list(recent_missions or ())

        if self._explicit_engine is not None:
            return self._run_explicit_engine(theme_spec, diff_spec, context)

        fallback_reason: str | None = None
        if self._mode == "hybrid":
            llm_result, fallback_reason = self._try_ollama(
                theme_spec=theme_spec,
                diff_spec=diff_spec,
                context=context,
            )
            if llm_result is not None:
                return llm_result

        return self._run_procedural(
            theme_spec=theme_spec,
            diff_spec=diff_spec,
            context=context,
            fallback_reason=fallback_reason,
        )


default_generator = MissionGenerator()


def generate_mission(theme: str, difficulty: int) -> dict[str, object]:
    """Convenience function returning a validated mission brief."""
    return default_generator.generate(theme=theme, difficulty=difficulty)
