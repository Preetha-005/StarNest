"""Unit tests for the context-aware StarNest mission generator."""

from __future__ import annotations

import pytest

from app.config import DIFFICULTY_BY_LEVEL, THEMES, VALID_THEME_IDS
from app.data.templates import THEME_SCENARIOS
from app.generator import (
    ContextAwareMissionEngine,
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
        "scenario_id": "fake-kepler",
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
    # Ensure unit test does not touch a live local Ollama server.
    gen = MissionGenerator(mode="procedural", seed=12)
    mission = gen.generate("exploration", 2)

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
    assert mission["scenario_id"]
    assert isinstance(mission["secondary_objectives"], list)
    assert isinstance(mission["challenges"], list)


@pytest.mark.parametrize("theme_id", VALID_THEME_IDS)
@pytest.mark.parametrize("difficulty", [1, 2, 3, 4, 5])
def test_all_eight_themes_and_five_difficulties_generate_coherent_missions(
    theme_id: str,
    difficulty: int,
) -> None:
    gen = MissionGenerator(mode="procedural", seed=101)
    mission = gen.generate(theme_id, difficulty)
    diff_spec = DIFFICULTY_BY_LEVEL[difficulty]

    assert mission["theme_id"] == theme_id
    assert mission["difficulty_level"] == difficulty
    assert mission["difficulty_label"] == diff_spec.label
    assert len(mission["secondary_objectives"]) == diff_spec.secondary_count
    assert len(mission["challenges"]) == diff_spec.challenge_count
    assert 115 <= mission["word_count"] <= 265

    # Confirm all generated sections originate from the single chosen scenario.
    scenario_lookup = {sc["id"]: sc for sc in THEME_SCENARIOS[theme_id]}
    chosen = scenario_lookup[mission["scenario_id"]]
    # Permanent title rule: always uses the scenario's single permanent title.
    assert mission["mission_title"] == chosen["titles"][0]
    assert mission["mission_location"] == chosen["location"]
    assert chosen["overview_core"] in mission["mission_overview"]
    assert mission["primary_objective"] == chosen["primary_objective"]
    assert mission["success_criteria"] == chosen["success_criteria"]
    assert set(mission["secondary_objectives"]).issubset(set(chosen["secondary_objectives"]))
    allowed_challenges = (
        set(chosen["challenges"]["simple"])
        | set(chosen["challenges"]["moderate"])
        | set(chosen["challenges"]["complex"])
    )
    assert set(mission["challenges"]).issubset(allowed_challenges)
    assert mission["plot_twist"] in chosen["twists"][diff_spec.complexity_tier]


def test_theme_accepts_slug_and_full_display_name() -> None:
    for theme in THEMES:
        assert normalize_and_validate_theme(theme.id) == theme.id
        assert normalize_and_validate_theme(f"  {theme.name.upper()}  ") == theme.id


def test_six_consecutive_generations_use_all_six_distinct_scenarios() -> None:
    gen = MissionGenerator(mode="procedural", seed=7)
    scenario_ids = [gen.generate("rescue", 3)["scenario_id"] for _ in range(6)]
    assert len(set(scenario_ids)) == 6


def test_ten_plus_generations_exhaust_cleanly_without_artificial_labels() -> None:
    gen = MissionGenerator(mode="procedural", seed=19)
    missions = [gen.generate("rescue", 3) for _ in range(15)]

    # First 6 are completely distinct scenarios; controlled reuse follows gracefully.
    assert len({m["scenario_id"] for m in missions[:6]}) == 6
    # Permanent title rule: each scenario keeps one permanent title on reuse,
    # with zero artificial "Directive" or bulletin number modifications.
    for mission in missions:
        assert "directive" not in mission["mission_title"].lower()
        assert "bulletin #" not in mission["mission_overview"].lower()
        assert mission["generation_source"] == "procedural"


def test_scenario_tracking_persists_beyond_five_recent_history_items() -> None:
    engine = ContextAwareMissionEngine(seed=42)
    gen = MissionGenerator(engine=engine)
    recent_five: list[dict[str, object]] = []
    seen_ids: list[str] = []

    for _ in range(6):
        mission = gen.generate("rescue", 3, recent_missions=recent_five)
        seen_ids.append(mission["scenario_id"])
        recent_five.insert(0, mission)
        recent_five = recent_five[:5]

    # Even though item #1 rolled out of the 5-item visible list, the 6th mission
    # still selects the last remaining unused scenario rather than repeating #1.
    assert len(set(seen_ids)) == 6
    assert len(engine.used_scenario_ids("rescue", 3)) == 6


def test_difficulty_changes_actual_objectives_challenges_and_stakes() -> None:
    gen_low = MissionGenerator(mode="procedural", seed=5)
    gen_high = MissionGenerator(mode="procedural", seed=5)

    # Pin both generators to the same scenario to inspect difficulty impact cleanly.
    low = gen_low.generate("rescue", 1)
    high = gen_high.generate("rescue", 5)

    assert len(low["secondary_objectives"]) == 1
    assert len(low["challenges"]) == 1
    assert len(high["secondary_objectives"]) == 3
    assert len(high["challenges"]) == 3
    assert "calm and predictable" in low["mission_overview"]
    assert "critical lows" in high["mission_overview"]
    assert low["plot_twist"] != high["plot_twist"]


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
