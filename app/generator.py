"""Context-aware procedural mission generation with scenario tracking.

Key responsibilities separated cleanly:
- ScenarioTracker: tracks used scenario IDs and variation signatures in memory
  independently of the 5-item visible mission history.
- ContextAwareMissionEngine: selects a single coherent base scenario per
  mission (prioritizing unused scenarios, then least-recently-used ones with
  fresh variations) and constructs every field from that shared scenario.
- MissionGenerator: validates inputs, runs generation behind a small
  `MissionEngine` protocol, validates structured output with Pydantic, checks
  duplicates, and retries when needed.
"""

from __future__ import annotations

import random
import threading
from collections import deque
from datetime import datetime, timezone
from typing import Protocol, Sequence
from uuid import uuid4

from pydantic import ValidationError

from app.config import (
    DIFFICULTY_BY_LEVEL,
    GENERATION_MAX_RETRIES,
    THEME_BY_ID,
    DifficultySpec,
    ThemeSpec,
)
from app.data.templates import ScenarioDict, THEME_SCENARIOS
from app.schemas import (
    MissionContent,
    normalize_and_validate_theme,
    validate_difficulty,
)


class MissionGenerationError(RuntimeError):
    """Raised when the engine fails or cannot produce a valid unique mission."""


class MissionEngine(Protocol):
    """Contract implemented by any mission brief generator backend."""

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


def _is_duplicate_content(
    candidate: MissionContent,
    recent_missions: Sequence[dict[str, object]],
    seen_keys: set[tuple[str, str]],
) -> bool:
    """Detect exact title+overview duplicates across seen and recent missions."""
    key = (
        candidate.mission_title.strip().lower(),
        candidate.mission_overview.strip().lower(),
    )
    if key in seen_keys:
        return True

    for existing in recent_missions:
        existing_title = str(existing.get("mission_title", "")).strip().lower()
        existing_overview = str(existing.get("mission_overview", "")).strip().lower()
        if existing_title == key[0] and existing_overview == key[1]:
            return True

    return False


class ScenarioTracker:
    """Tracks used scenario IDs and (scenario, difficulty, title, twist) combos.

    Stored separately from the 5-item visible mission history so duplicate
    avoidance remembers every scenario used in the current server session.
    """

    def __init__(self) -> None:
        self._scenario_order: dict[tuple[str, int], deque[str]] = {}
        self._used_variants: set[tuple[str, int, str, int, int]] = set()
        self._lock = threading.Lock()

    def reset(self) -> None:
        with self._lock:
            self._scenario_order.clear()
            self._used_variants.clear()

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
                # Fall back to any scenario not seen yet before reusing old ones.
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

    def choose_variant_indices(
        self,
        theme_id: str,
        difficulty: int,
        scenario_id: str,
        title_count: int,
        twist_count: int,
        rng: random.Random,
    ) -> tuple[int, int]:
        """Prefer fresh (title, twist) pairs—and fresh individual indices—on reuse."""
        all_pairs = [
            (t_idx, w_idx)
            for t_idx in range(title_count)
            for w_idx in range(twist_count)
        ]
        with self._lock:
            used_for_scenario = [
                (pair_t, pair_w)
                for (th, diff, sc, pair_t, pair_w) in self._used_variants
                if th == theme_id and diff == difficulty and sc == scenario_id
            ]
            used_titles = {pair_t for pair_t, _ in used_for_scenario}
            used_twists = {pair_w for _, pair_w in used_for_scenario}

            # Best: neither the title nor the twist has been used yet for this scenario.
            fully_fresh = [
                pair
                for pair in all_pairs
                if pair[0] not in used_titles and pair[1] not in used_twists
            ]
            if fully_fresh:
                chosen = rng.choice(fully_fresh)
            else:
                unused_pairs = [
                    pair
                    for pair in all_pairs
                    if (theme_id, difficulty, scenario_id, pair[0], pair[1])
                    not in self._used_variants
                ]
                chosen = rng.choice(unused_pairs) if unused_pairs else rng.choice(all_pairs)

            self._used_variants.add(
                (theme_id, difficulty, scenario_id, chosen[0], chosen[1])
            )
            return chosen

    def used_scenario_ids(self, theme_id: str, difficulty: int) -> list[str]:
        """Return ordered scenario IDs already generated for a theme+difficulty."""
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

    # If the target tier pool has fewer items than requested, supplement with
    # adjacent compatible challenges from the same scenario only.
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
    if diff_spec.level == 2:
        return f"{core} {diff_spec.stakes_note} {diff_spec.pressure_note}"
    return (
        f"{core} {diff_spec.stakes_note} {diff_spec.pressure_note}"
    )


def build_mission_from_scenario(
    scenario: ScenarioDict,
    theme_spec: ThemeSpec,
    diff_spec: DifficultySpec,
    title_index: int,
    twist_index: int,
    rng: random.Random,
) -> dict[str, object]:
    """Construct all 10 mission fields from one shared, coherent scenario."""
    tier = diff_spec.complexity_tier
    titles: list[str] = scenario["titles"]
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
        "mission_title": titles[title_index % len(titles)],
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
    """Offline procedural engine ensuring every mission stays internally coherent."""

    def __init__(self, seed: int | None = None) -> None:
        self._rng = random.Random(seed)
        self._tracker = ScenarioTracker()
        self._lock = threading.Lock()

    def reset_tracking(self) -> None:
        """Clear tracked scenarios and variations (useful in unit tests)."""
        self._tracker.reset()

    def used_scenario_ids(self, theme_id: str, difficulty: int) -> list[str]:
        """Expose used scenario IDs for verification and diagnostics."""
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
            title_count = len(scenario["titles"])
            twist_count = len(scenario["twists"][diff_spec.complexity_tier])
            title_idx, twist_idx = self._tracker.choose_variant_indices(
                theme_id=theme_id,
                difficulty=difficulty,
                scenario_id=str(scenario["id"]),
                title_count=title_count,
                twist_count=twist_count,
                rng=self._rng,
            )
            return build_mission_from_scenario(
                scenario=scenario,
                theme_spec=theme_spec,
                diff_spec=diff_spec,
                title_index=title_idx,
                twist_index=twist_idx,
                rng=self._rng,
            )


class MissionGenerator:
    """Validates inputs, enforces structured output, and avoids duplicates."""

    def __init__(
        self,
        engine: MissionEngine | None = None,
        max_retries: int = GENERATION_MAX_RETRIES,
        seed: int | None = None,
    ) -> None:
        self._engine = engine or ContextAwareMissionEngine(seed=seed)
        self._max_retries = max(1, max_retries)
        self._seen_keys: set[tuple[str, str]] = set()
        self._lock = threading.Lock()

    def reset_history(self) -> None:
        """Clear duplicate tracking and engine scenario memory (useful in tests)."""
        with self._lock:
            self._seen_keys.clear()
        if hasattr(self._engine, "reset_tracking"):
            self._engine.reset_tracking()  # type: ignore[attr-defined]

    def generate(
        self,
        theme: str,
        difficulty: int,
        recent_missions: Sequence[dict[str, object]] | None = None,
    ) -> dict[str, object]:
        """Generate and return a validated, coherent mission brief."""
        theme_id = normalize_and_validate_theme(theme)
        valid_difficulty = validate_difficulty(difficulty)
        diff_spec = DIFFICULTY_BY_LEVEL[valid_difficulty]
        context = list(recent_missions or ())

        last_error: str | None = None
        fallback_payload: dict[str, object] | None = None
        allow_controlled_reuse = isinstance(self._engine, ContextAwareMissionEngine)

        for attempt in range(self._max_retries):
            try:
                raw_candidate = self._engine.create_candidate(
                    theme_id=theme_id,
                    difficulty=valid_difficulty,
                    recent_missions=context,
                    attempt=attempt,
                )
            except Exception as exc:
                raise MissionGenerationError(
                    "Mission generation failed unexpectedly. Please try again."
                ) from exc

            try:
                content = MissionContent.model_validate(raw_candidate)
            except ValidationError:
                last_error = "Generated mission output was incomplete or invalid."
                continue

            scenario_id = str(raw_candidate.get("scenario_id", ""))
            payload = content.model_dump()
            payload["mission_theme"] = THEME_BY_ID[theme_id].name
            payload["difficulty_level"] = valid_difficulty
            payload.update(
                {
                    "id": uuid4().hex[:12],
                    "theme_id": theme_id,
                    "scenario_id": scenario_id,
                    "difficulty_label": diff_spec.label,
                    "word_count": _count_words(content),
                    "created_at": datetime.now(timezone.utc).isoformat(),
                }
            )
            fallback_payload = payload

            with self._lock:
                if _is_duplicate_content(content, context, self._seen_keys):
                    last_error = "Generated mission duplicated a previous brief."
                    continue
                self._seen_keys.add(
                    (
                        content.mission_title.strip().lower(),
                        content.mission_overview.strip().lower(),
                    )
                )

            return payload

        # Finite procedural pools eventually exhaust every title+overview pair;
        # when that happens, return the least-recently-used coherent variation
        # instead of crashing or inventing artificial "Directive #1" labels.
        if allow_controlled_reuse and fallback_payload is not None:
            return fallback_payload

        raise MissionGenerationError(
            last_error or "Could not generate a unique mission after multiple attempts."
        )


default_generator = MissionGenerator()


def generate_mission(theme: str, difficulty: int) -> dict[str, object]:
    """Convenience function returning a coherent mission brief for a theme and difficulty."""
    return default_generator.generate(theme=theme, difficulty=difficulty)
