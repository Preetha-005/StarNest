"""Mission generation service with structured validation and duplicate avoidance.

The generation logic is separated behind a small `MissionEngine` protocol so
the active offline procedural engine can be tested cleanly—and could later be
swapped with another provider without altering the API routes or store.
"""

from __future__ import annotations

import random
import threading
from datetime import datetime, timezone
from typing import Protocol, Sequence
from uuid import uuid4

from pydantic import ValidationError

from app.config import (
    DIFFICULTY_BY_LEVEL,
    GENERATION_MAX_RETRIES,
    THEME_BY_ID,
)
from app.data.templates import MISSION_TEMPLATES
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
    """Approximate word count across the player-facing mission brief fields."""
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


def _is_duplicate(
    candidate: MissionContent,
    recent_missions: Sequence[dict[str, object]],
    seen_keys: set[tuple[str, str]],
) -> bool:
    """Check whether a candidate exactly duplicates a recent or seen mission."""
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


class ProceduralMissionEngine:
    """Offline procedural generator scaling storylines by theme and difficulty."""

    def __init__(self, seed: int | None = None) -> None:
        self._rng = random.Random(seed)
        self._lock = threading.Lock()
        self._revision_counter = 0

    def _pick_distinct(self, pool: Sequence[str], count: int) -> list[str]:
        safe_count = min(count, len(pool))
        return self._rng.sample(list(pool), k=safe_count)

    def _pick_preferring_unused(
        self,
        pool: Sequence[str],
        avoid: set[str],
    ) -> str:
        fresh = [item for item in pool if item.strip().lower() not in avoid]
        if fresh:
            return self._rng.choice(fresh)
        return self._rng.choice(list(pool))

    def create_candidate(
        self,
        theme_id: str,
        difficulty: int,
        recent_missions: Sequence[dict[str, object]],
        attempt: int,
    ) -> dict[str, object]:
        theme_spec = THEME_BY_ID[theme_id]
        diff_spec = DIFFICULTY_BY_LEVEL[difficulty]
        tier = diff_spec.complexity_tier
        data = MISSION_TEMPLATES[theme_id]

        recent_titles = {
            str(item.get("mission_title", "")).strip().lower()
            for item in recent_missions
        }
        recent_locations = {
            str(item.get("mission_location", "")).strip().lower()
            for item in recent_missions
        }
        recent_overviews = {
            str(item.get("mission_overview", "")).strip().lower()
            for item in recent_missions
        }

        titles_pool: list[str] = data["titles"][tier]  # type: ignore[index]
        locations_pool: list[str] = data["locations"]  # type: ignore[assignment]
        overviews_pool: list[str] = data["overviews"][tier]  # type: ignore[index]
        primary_pool: list[str] = data["primary_objectives"][tier]  # type: ignore[index]
        secondary_pool: list[str] = data["secondary_objectives"]  # type: ignore[assignment]
        challenges_pool: list[str] = data["challenges"][tier]  # type: ignore[index]
        twists_pool: list[str] = data["twists"][tier]  # type: ignore[index]
        success_pool: list[str] = data["success_criteria"][tier]  # type: ignore[index]

        with self._lock:
            title = self._pick_preferring_unused(titles_pool, recent_titles)
            location = self._pick_preferring_unused(locations_pool, recent_locations)
            overview = self._pick_preferring_unused(overviews_pool, recent_overviews)
            primary_objective = self._rng.choice(primary_pool)
            secondary_objectives = self._pick_distinct(
                secondary_pool, diff_spec.secondary_count
            )
            challenges = self._pick_distinct(
                challenges_pool, diff_spec.challenge_count
            )
            plot_twist = self._rng.choice(twists_pool)
            success_criteria = self._rng.choice(success_pool)

            # On late retry attempts, attach a crisp mission designation so
            # rapid consecutive requests for the same theme/difficulty stay unique.
            if attempt >= 4:
                self._revision_counter += 1
                title = f"{title} (Directive {self._revision_counter})"
                overview = (
                    f"{overview} Updated field bulletin #{self._revision_counter} "
                    f"places this assignment in {location}."
                )

        return {
            "mission_title": title,
            "mission_theme": theme_spec.name,
            "difficulty_level": difficulty,
            "mission_location": location,
            "mission_overview": overview,
            "primary_objective": primary_objective,
            "secondary_objectives": secondary_objectives,
            "challenges": challenges,
            "plot_twist": plot_twist,
            "success_criteria": success_criteria,
        }


class MissionGenerator:
    """Validates inputs, enforces structured output, and retries on duplicates."""

    def __init__(
        self,
        engine: MissionEngine | None = None,
        max_retries: int = GENERATION_MAX_RETRIES,
        seed: int | None = None,
    ) -> None:
        self._engine = engine or ProceduralMissionEngine(seed=seed)
        self._max_retries = max(1, max_retries)
        self._seen_keys: set[tuple[str, str]] = set()
        self._lock = threading.Lock()

    def reset_history(self) -> None:
        """Clear in-memory duplicate tracking (handy for unit tests)."""
        with self._lock:
            self._seen_keys.clear()

    def generate(
        self,
        theme: str,
        difficulty: int,
        recent_missions: Sequence[dict[str, object]] | None = None,
    ) -> dict[str, object]:
        """Generate and return a validated, unique structured mission brief."""
        theme_id = normalize_and_validate_theme(theme)
        valid_difficulty = validate_difficulty(difficulty)
        diff_spec = DIFFICULTY_BY_LEVEL[valid_difficulty]
        context = list(recent_missions or ())

        last_error: str | None = None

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

            with self._lock:
                if _is_duplicate(content, context, self._seen_keys):
                    last_error = "Generated mission duplicated a previous brief."
                    continue
                self._seen_keys.add(
                    (
                        content.mission_title.strip().lower(),
                        content.mission_overview.strip().lower(),
                    )
                )

            payload = content.model_dump()
            # Ensure canonical theme display name and difficulty stay authoritative.
            payload["mission_theme"] = THEME_BY_ID[theme_id].name
            payload["difficulty_level"] = valid_difficulty
            payload.update(
                {
                    "id": uuid4().hex[:12],
                    "theme_id": theme_id,
                    "difficulty_label": diff_spec.label,
                    "word_count": _count_words(content),
                    "created_at": datetime.now(timezone.utc).isoformat(),
                }
            )
            return payload

        raise MissionGenerationError(
            last_error or "Could not generate a unique mission after multiple attempts."
        )


default_generator = MissionGenerator()


def generate_mission(theme: str, difficulty: int) -> dict[str, object]:
    """Convenience function returning a unique mission brief for a theme and difficulty."""
    return default_generator.generate(theme=theme, difficulty=difficulty)
