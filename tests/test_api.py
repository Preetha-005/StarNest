"""Integration tests for StarNest – AI Mission Studio REST endpoints."""

from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from app.config import VALID_THEME_IDS
from app.generator import MissionGenerator
from app.main import create_app
from app.store import MissionStore


class FailingEngine:
    """Mock engine that always raises to verify graceful API error handling."""

    def create_candidate(self, theme_id, difficulty, recent_missions, attempt):
        raise RuntimeError("Simulated generation failure")


class DuplicateEngine:
    """Mock engine that returns the exact same mission on every attempt."""

    def create_candidate(self, theme_id, difficulty, recent_missions, attempt):
        return {
            "mission_title": "Static Signal",
            "mission_theme": "Rescue",
            "difficulty_level": difficulty,
            "mission_location": "Orbit Nine, Sector A",
            "mission_overview": "A quiet shuttle is waiting beside the beacon for a steady tow back to harbor.",
            "primary_objective": "Attach the tow line and escort the shuttle home.",
            "secondary_objectives": ["Check beacon battery."],
            "challenges": ["Mild orbital drift."],
            "plot_twist": "A small maintenance bot waves from the viewport.",
            "success_criteria": "Return the shuttle safely to dock.",
        }


@pytest.fixture
def client() -> TestClient:
    app = create_app(
        generator=MissionGenerator(mode="procedural", seed=42),
        store=MissionStore(),
    )
    return TestClient(app)


def test_root_serves_studio_ui(client: TestClient) -> None:
    response = client.get("/")
    assert response.status_code == 200
    assert "text/html" in response.headers["content-type"]
    assert "StarNest" in response.text
    assert "Mission Briefing Desk" in response.text
    assert response.headers["x-content-type-options"] == "nosniff"
    assert response.headers["x-frame-options"] == "DENY"


def test_health_endpoint(client: TestClient) -> None:
    res = client.get("/health")
    assert res.status_code == 200
    body = res.json()
    assert body["status"] == "ok"
    assert body["stored_missions"] == 0
    assert body["total_generated"] == 0


def test_themes_endpoint_returns_eight_themes_and_five_difficulties(client: TestClient) -> None:
    res = client.get("/api/themes")
    assert res.status_code == 200
    body = res.json()

    assert [t["id"] for t in body["themes"]] == list(VALID_THEME_IDS)
    assert len(body["themes"]) == 8
    assert [d["level"] for d in body["difficulties"]] == [1, 2, 3, 4, 5]
    assert [d["label"] for d in body["difficulties"]] == [
        "Beginner",
        "Easy",
        "Moderate",
        "Hard",
        "Extreme",
    ]


def test_empty_history_returns_zero_missions(client: TestClient) -> None:
    res = client.get("/api/missions/history")
    assert res.status_code == 200
    body = res.json()
    assert body["count"] == 0
    assert body["limit"] == 5
    assert body["missions"] == []


@pytest.mark.parametrize("theme_id", VALID_THEME_IDS)
def test_generate_mission_for_every_theme(client: TestClient, theme_id: str) -> None:
    res = client.post(
        "/api/missions/generate",
        json={"theme": theme_id, "difficulty": 3},
    )
    assert res.status_code == 201
    mission = res.json()

    assert mission["theme_id"] == theme_id
    assert mission["difficulty_level"] == 3
    assert mission["difficulty_label"] == "Moderate"
    assert mission["mission_title"]
    assert mission["mission_location"]
    assert mission["mission_overview"]
    assert mission["primary_objective"]
    assert len(mission["secondary_objectives"]) == 2
    assert len(mission["challenges"]) == 2
    assert mission["plot_twist"]
    assert mission["success_criteria"]


def test_generate_accepts_full_theme_name(client: TestClient) -> None:
    res = client.post(
        "/api/missions/generate",
        json={"theme": "Mystery & Investigation", "difficulty": 5},
    )
    assert res.status_code == 201
    body = res.json()
    assert body["mission_theme"] == "Mystery & Investigation"
    assert body["difficulty_level"] == 5
    assert body["difficulty_label"] == "Extreme"


def test_history_keeps_latest_five_in_newest_first_order(client: TestClient) -> None:
    created_ids = []
    scenario_ids = []
    for _ in range(7):
        res = client.post(
            "/api/missions/generate",
            json={"theme": "exploration", "difficulty": 4},
        )
        assert res.status_code == 201
        body = res.json()
        created_ids.append(body["id"])
        scenario_ids.append(body["scenario_id"])

    # First 6 calls with identical inputs use all 6 distinct scenarios.
    assert len(set(scenario_ids[:6])) == 6

    history_res = client.get("/api/missions/history")
    assert history_res.status_code == 200
    body = history_res.json()
    assert body["count"] == 5
    assert body["total_generated"] == 7
    assert [m["id"] for m in body["missions"]] == list(reversed(created_ids[-5:]))


@pytest.mark.parametrize(
    ("payload", "expected_text"),
    [
        ({"theme": "", "difficulty": 3}, "empty"),
        ({"theme": "   ", "difficulty": 3}, "empty"),
        ({"theme": "unknown-theme", "difficulty": 3}, "Invalid mission theme"),
        ({"theme": None, "difficulty": 3}, "required"),
        ({"theme": 123, "difficulty": 3}, "text string"),
        ({"difficulty": 3}, "required"),
        ({"theme": "rescue", "difficulty": ""}, "empty"),
        ({"theme": "rescue", "difficulty": None}, "required"),
        ({"theme": "rescue"}, "required"),
        ({"theme": "rescue", "difficulty": 0}, "between 1 and 5"),
        ({"theme": "rescue", "difficulty": -1}, "between 1 and 5"),
        ({"theme": "rescue", "difficulty": 6}, "between 1 and 5"),
        ({"theme": "rescue", "difficulty": 2.5}, "whole number"),
        ({"theme": "rescue", "difficulty": True}, "whole number"),
        ({"theme": "rescue", "difficulty": False}, "whole number"),
        ({"theme": "rescue", "difficulty": "hard"}, "whole number"),
        ({"theme": "rescue", "difficulty": "3"}, "whole number"),
    ],
)
def test_invalid_inputs_return_friendly_422_errors(
    client: TestClient,
    payload: dict[str, object],
    expected_text: str,
) -> None:
    res = client.post("/api/missions/generate", json=payload)
    assert res.status_code == 422
    body = res.json()
    assert body["error"] == "Validation failed"
    assert expected_text.lower() in body["message"].lower()
    assert len(body["details"]) >= 1


def test_malformed_json_and_empty_body(client: TestClient) -> None:
    bad = client.post(
        "/api/missions/generate",
        content="{broken json",
        headers={"Content-Type": "application/json"},
    )
    assert bad.status_code == 400
    assert bad.json()["error"] == "Invalid JSON"

    empty = client.post("/api/missions/generate", json={})
    assert empty.status_code == 422
    assert len(empty.json()["details"]) == 2


def test_generation_failure_returns_502_and_does_not_store_history() -> None:
    app = create_app(
        generator=MissionGenerator(engine=FailingEngine(), max_retries=2),
        store=MissionStore(),
    )
    test_client = TestClient(app)

    res = test_client.post(
        "/api/missions/generate",
        json={"theme": "rescue", "difficulty": 3},
    )
    assert res.status_code == 502
    assert res.json()["error"] == "Generation failed"

    history = test_client.get("/api/missions/history").json()
    assert history["count"] == 0


def test_repeated_duplicates_fail_gracefully_after_retries() -> None:
    app = create_app(
        generator=MissionGenerator(engine=DuplicateEngine(), max_retries=2),
        store=MissionStore(),
    )
    test_client = TestClient(app)

    first = test_client.post(
        "/api/missions/generate",
        json={"theme": "rescue", "difficulty": 1},
    )
    assert first.status_code == 201

    second = test_client.post(
        "/api/missions/generate",
        json={"theme": "rescue", "difficulty": 1},
    )
    assert second.status_code == 502
    assert "duplicate" in second.json()["message"].lower()

    history = test_client.get("/api/missions/history").json()
    assert history["count"] == 1
