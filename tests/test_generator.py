"""Unit tests for the StarNest mission generator and engine validation."""

from __future__ import annotations

import pytest

from app.config import DIFFICULTY_BY_LEVEL, THEMES, VALID_THEME_IDS
from app.generator import (
    MissionGenerationError,
    MissionGenerator,
    default_generator,
    generate_mission,
)
from app.schemas import normalize_and_validate_theme, validate_difficulty


class FakeEngine:
    """Scripted mock engine for testing retries, duplicates, and failures."""

    def __init__(self, responses: list[dict[str, object] | Exception]) -> None:
        self._responses = list(responses)
        self.calls: list[dict[str, object]] = []

    def create_candidate(
        self,
        theme_id: str,
        difficulty: int,
        recent_missions,
        attempt: int,
    ) -> dict[str, object]:
        self.calls.append(
            {
                "theme_id": theme_id,
                "difficulty": difficulty,
                "recent_count": len(recent_missions),
                "attempt": attempt,
            }
        )
        item = self._responses.pop(0)
        if isinstance(item, Exception):
            raise item
        return item


def _valid_candidate(
    title: str = "Echoes of Kepler",
    overview: str = "Your science crew discovers a faint pulse drifting behind a quiet ice moon and must uncover its origin.",
    theme: str = "Exploration",
    difficulty: int = 3,
) -> dict[str, object]:
    return {
        "mission_title": title,
        "mission_theme": theme,
        "difficulty_level": difficulty,
        "mission_location": "Kepler Reach, Moon Four",
        "mission_overview": overview,
        "primary_objective": "Scan the pulse source and record verified telemetry.",
        "secondary_objectives": ["Collect ice core samples.", "Verify beacon power."],
        "challenges": ["Shifting magnetic interference.", "Limited shuttle fuel."],
        "plot_twist": "The signal comes from an older probe bearing your fleet insignia.",
        "success_criteria": "Return safely with verified sensor logs and an intact crew.",
    }


def test_module_generate_mission_returns_ten_required_fields() -> None:
    default_generator.reset_history()
    mission = generate_mission("exploration", 2)

    required_fields = {
        "mission_title",
        "mission_theme",
        "difficulty_level",
        "mission_location",
        "mission_overview",
        "primary_objective",
        "secondary_objectives",
        "challenges",
        "plot_twist",
        "success_criteria",
    }
    assert required_fields.issubset(mission.keys())
    assert mission["mission_theme"] == "Exploration"
    assert mission["difficulty_level"] == 2
    assert mission["difficulty_label"] == "Easy"
    assert isinstance(mission["secondary_objectives"], list)
    assert isinstance(mission["challenges"], list)
    assert mission["word_count"] > 40


@pytest.mark.parametrize("theme_id", VALID_THEME_IDS)
@pytest.mark.parametrize("difficulty", [1, 2, 3, 4, 5])
def test_all_eight_themes_and_five_difficulties_generate_valid_missions(
    theme_id: str,
    difficulty: int,
) -> None:
    gen = MissionGenerator(seed=101)
    mission = gen.generate(theme_id, difficulty)
    diff_spec = DIFFICULTY_BY_LEVEL[difficulty]

    assert mission["theme_id"] == theme_id
    assert mission["difficulty_level"] == difficulty
    assert mission["difficulty_label"] == diff_spec.label
    assert len(mission["secondary_objectives"]) == diff_spec.secondary_count
    assert len(mission["challenges"]) == diff_spec.challenge_count
    assert mission["mission_title"]
    assert mission["mission_overview"]


def test_theme_accepts_slug_and_full_display_name() -> None:
    for theme in THEMES:
        assert normalize_and_validate_theme(theme.id) == theme.id
        assert normalize_and_validate_theme(f"  {theme.name.upper()}  ") == theme.id


def test_consecutive_generations_stay_unique() -> None:
    gen = MissionGenerator(seed=7)
    seen = set()
    for _ in range(15):
        mission = gen.generate("mystery-investigation", 5)
        seen.add((mission["mission_title"], mission["mission_overview"]))
    assert len(seen) == 15


def test_duplicate_candidate_triggers_retry_with_recent_context() -> None:
    duplicate = _valid_candidate()
    fresh = _valid_candidate(
        title="Signal Beyond the Drift",
        overview="An unknown vessel drifts across a quiet trade lane, repeating a gentle beacon pattern every ten minutes.",
    )
    engine = FakeEngine([duplicate, fresh])
    gen = MissionGenerator(engine=engine, max_retries=3)

    result = gen.generate("exploration", 3, recent_missions=[duplicate])
    assert result["mission_title"] == "Signal Beyond the Drift"
    assert len(engine.calls) == 2
    assert engine.calls[0]["recent_count"] == 1


def test_incomplete_candidate_triggers_retry_and_raises_after_exhaustion() -> None:
    bad_payload = {"mission_title": "Incomplete"}
    engine = FakeEngine([bad_payload, bad_payload])
    gen = MissionGenerator(engine=engine, max_retries=2)

    with pytest.raises(MissionGenerationError, match="incomplete or invalid"):
        gen.generate("rescue", 2)


def test_engine_exception_wraps_cleanly_in_generation_error() -> None:
    engine = FakeEngine([TimeoutError("upstream timeout")])
    gen = MissionGenerator(engine=engine, max_retries=2)

    with pytest.raises(MissionGenerationError, match="failed unexpectedly"):
        gen.generate("survival", 4)


@pytest.mark.parametrize("bad_theme", ["", "   ", "pirates", None, 42, ["rescue"]])
def test_invalid_themes_raise_value_error(bad_theme: object) -> None:
    with pytest.raises(ValueError):
        normalize_and_validate_theme(bad_theme)


@pytest.mark.parametrize("bad_difficulty", [0, -3, 6, 99, 2.5, True, False, "3", "", None])
def test_invalid_difficulties_raise_value_error(bad_difficulty: object) -> None:
    with pytest.raises(ValueError):
        validate_difficulty(bad_difficulty)
