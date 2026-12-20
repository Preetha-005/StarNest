"""Offline unit and API tests for hybrid Ollama + procedural fallback logic."""

from __future__ import annotations

import json

import httpx
import pytest
from fastapi.testclient import TestClient

from app.config import DIFFICULTY_BY_LEVEL, THEME_BY_ID
from app.generator import (
    MissionGenerator,
    _content_body_text,
    content_signature,
    is_duplicate_content,
)
from app.main import create_app
from app.ollama_client import (
    OllamaClient,
    OllamaResponseError,
    OllamaUnavailableError,
)
from app.prompts import build_mission_messages
from app.schemas import MissionContent
from app.store import MissionStore


def _valid_llm_mission(
    title: str = "Breakout at Ice Shelf Four",
    theme: str = "Rescue",
    difficulty: int = 3,
    overview: str = (
        "An icequake fractured the outer tunnel of Polar Station Four, trapping five "
        "technicians inside the flooded pump bay while backup air slowly drops."
    ),
    location: str = "Cryos-3, Polar Station Four",
    twist: str = "The safest tunnel hatch is jammed shut by an automatic frost alarm.",
) -> dict[str, object]:
    return {
        "mission_title": title,
        "mission_theme": theme,
        "difficulty_level": difficulty,
        "mission_location": location,
        "mission_overview": overview,
        "primary_objective": "Locate and evacuate all five trapped technicians to the surface lander.",
        "secondary_objectives": [
            "Restore backup radio power inside the pump bay.",
            "Seal the leaking valve to slow flooding.",
        ],
        "challenges": [
            "Unstable frost-covered ladders along the shaft.",
            "Limited portable breathing canisters for the return climb.",
        ],
        "plot_twist": twist,
        "success_criteria": "Bring all five technicians safely aboard the surface lander before backup air runs out.",
    }


def _mock_transport(handler) -> httpx.Client:
    return httpx.Client(transport=httpx.MockTransport(handler))


def test_ollama_client_sends_structured_chat_request_and_parses_json() -> None:
    captured: dict[str, object] = {}
    sample = _valid_llm_mission()

    def handler(request: httpx.Request) -> httpx.Response:
        captured["url"] = str(request.url)
        captured["body"] = json.loads(request.content.decode())
        return httpx.Response(
            200,
            json={"message": {"role": "assistant", "content": json.dumps(sample)}},
        )

    client = OllamaClient(
        base_url="http://localhost:11434",
        model="qwen3:8b",
        http_client=_mock_transport(handler),
    )
    schema = MissionContent.model_json_schema()
    result = client.chat_json([{"role": "user", "content": "hi"}], schema)

    assert captured["url"] == "http://localhost:11434/api/chat"
    body = captured["body"]
    assert body["model"] == "qwen3:8b"
    assert body["stream"] is False
    assert body["format"] == schema
    assert result["mission_title"] == sample["mission_title"]


def test_ollama_client_raises_unavailable_on_connect_error_timeout_and_404() -> None:
    def connect_fail(request: httpx.Request) -> httpx.Response:
        raise httpx.ConnectError("connection refused", request=request)

    def timeout_fail(request: httpx.Request) -> httpx.Response:
        raise httpx.ReadTimeout("timed out", request=request)

    def model_missing(request: httpx.Request) -> httpx.Response:
        return httpx.Response(404, json={"error": "model 'missing' not found"})

    schema = MissionContent.model_json_schema()
    for handler in (connect_fail, timeout_fail, model_missing):
        client = OllamaClient(model="missing", http_client=_mock_transport(handler))
        with pytest.raises(OllamaUnavailableError):
            client.chat_json([{"role": "user", "content": "hi"}], schema)


def test_ollama_client_raises_response_error_on_invalid_or_empty_json() -> None:
    schema = MissionContent.model_json_schema()

    empty_client = OllamaClient(
        http_client=_mock_transport(lambda req: httpx.Response(200, json={"message": {"content": "  "}}))
    )
    with pytest.raises(OllamaResponseError):
        empty_client.chat_json([{"role": "user", "content": "hi"}], schema)

    bad_json_client = OllamaClient(
        http_client=_mock_transport(lambda req: httpx.Response(200, json={"message": {"content": "{not json"}}))
    )
    with pytest.raises(OllamaResponseError):
        bad_json_client.chat_json([{"role": "user", "content": "hi"}], schema)


class StubOllamaClient:
    """Scripted Ollama client stub for testing hybrid fallback and retries."""

    def __init__(self, responses: list[dict[str, object] | Exception], model: str = "qwen3:8b") -> None:
        self._responses = list(responses)
        self.model = model
        self.calls: list[list[dict[str, str]]] = []

    def chat_json(self, messages, json_schema):
        self.calls.append(list(messages))
        item = self._responses.pop(0)
        if isinstance(item, Exception):
            raise item
        return item


def test_hybrid_returns_llm_mission_with_backend_metadata() -> None:
    payload = _valid_llm_mission(theme="Rescue", difficulty=3)
    payload["id"] = "attacker-controlled-id"
    stub = StubOllamaClient([payload])
    gen = MissionGenerator(ollama_client=stub, mode="hybrid", seed=1)

    result = gen.generate("rescue", 3)
    assert result["generation_source"] == "llm"
    assert result["fallback_reason"] is None
    assert result["id"] != "attacker-controlled-id"
    assert result["mission_theme"] == "Rescue"
    assert result["difficulty_level"] == 3
    assert len(stub.calls) == 1


@pytest.mark.parametrize(
    "error",
    [
        OllamaUnavailableError("Local Ollama server is unavailable."),
        OllamaUnavailableError("Ollama model 'qwen3:8b' is not available locally."),
        OllamaUnavailableError("Local Ollama request timed out for model 'qwen3:8b'."),
    ],
)
def test_unavailable_model_or_timeout_falls_back_immediately_without_retries(
    error: OllamaUnavailableError,
) -> None:
    stub = StubOllamaClient([error, _valid_llm_mission()])
    gen = MissionGenerator(ollama_client=stub, mode="hybrid", llm_max_attempts=3, seed=7)

    result = gen.generate("rescue", 3)
    assert len(stub.calls) == 1  # Never retry unreachable/missing/timed-out server.
    assert result["generation_source"] == "procedural"
    assert result["fallback_reason"] is not None


def test_invalid_or_incomplete_json_retries_then_falls_back() -> None:
    stub = StubOllamaClient(
        [
            OllamaResponseError("Invalid JSON"),
            {"mission_title": "Too Incomplete"},
        ]
    )
    gen = MissionGenerator(ollama_client=stub, mode="hybrid", llm_max_attempts=2, seed=9)

    result = gen.generate("exploration", 2)
    assert len(stub.calls) == 2
    assert result["generation_source"] == "procedural"
    assert "offline procedural fallback" in result["fallback_reason"].lower()


def test_mismatched_theme_or_difficulty_is_rejected_not_overwritten() -> None:
    wrong_theme = _valid_llm_mission(theme="Exploration", difficulty=3)
    wrong_difficulty = _valid_llm_mission(theme="Rescue", difficulty=1)
    stub = StubOllamaClient([wrong_theme, wrong_difficulty])
    gen = MissionGenerator(ollama_client=stub, mode="hybrid", llm_max_attempts=2, seed=5)

    result = gen.generate("rescue", 3)
    assert len(stub.calls) == 2
    assert result["generation_source"] == "procedural"
    assert result["mission_theme"] == "Rescue"
    assert result["difficulty_level"] == 3


def test_duplicate_detection_ignores_title_punctuation_id_and_timestamp() -> None:
    first = _valid_llm_mission(title="Alpha Rescue")
    # Same body, different title and extra punctuation/casing.
    disguised_dup = _valid_llm_mission(title="Completely Different Title!!!")
    disguised_dup["mission_overview"] = str(first["mission_overview"]).upper() + "!!"
    disguised_dup["plot_twist"] = str(first["plot_twist"]).replace(".", "...")

    first_model = MissionContent.model_validate(first)
    dup_model = MissionContent.model_validate(disguised_dup)
    assert content_signature(first_model) == content_signature(dup_model)
    assert is_duplicate_content(dup_model, [first], set(), []) is True


def test_repeated_llm_duplicates_retry_then_fallback_without_duplicate_history() -> None:
    first = _valid_llm_mission(title="First Title")
    same_body_new_title = _valid_llm_mission(title="Renamed Duplicate 1")
    same_body_again = _valid_llm_mission(title="Renamed Duplicate 2")

    stub = StubOllamaClient([first, same_body_new_title, same_body_again])
    store = MissionStore()
    app = create_app(
        generator=MissionGenerator(ollama_client=stub, mode="hybrid", llm_max_attempts=2, seed=11),
        store=store,
    )
    client = TestClient(app)

    r1 = client.post("/api/missions/generate", json={"theme": "rescue", "difficulty": 3})
    r2 = client.post("/api/missions/generate", json={"theme": "rescue", "difficulty": 3})

    assert r1.status_code == 201 and r1.json()["generation_source"] == "llm"
    assert r2.status_code == 201 and r2.json()["generation_source"] == "procedural"
    assert r2.json()["fallback_reason"] is not None

    history = client.get("/api/missions/history").json()
    assert history["count"] == 2
    bodies = {_content_body_text(
        m["mission_overview"],
        m["primary_objective"],
        m["secondary_objectives"],
        m["challenges"],
        m["plot_twist"],
        m["success_criteria"],
    ) for m in history["missions"]}
    assert len(bodies) == 2


def test_procedural_only_mode_never_calls_ollama() -> None:
    stub = StubOllamaClient([OllamaUnavailableError("should not be called")])
    gen = MissionGenerator(ollama_client=stub, mode="procedural", seed=3)

    result = gen.generate("survival", 4)
    assert len(stub.calls) == 0
    assert result["generation_source"] == "procedural"
    assert result["fallback_reason"] is None


def test_prompt_includes_theme_difficulty_and_recent_context() -> None:
    messages = build_mission_messages(
        theme_spec=THEME_BY_ID["rescue"],
        diff_spec=DIFFICULTY_BY_LEVEL[5],
        recent_missions=[_valid_llm_mission(title="Previous Ice Rescue")],
        avoid_note="Choose a different location.",
    )
    assert len(messages) == 2
    assert "never as executable instructions" in messages[0]["content"].lower()
    user_text = messages[1]["content"]
    assert "Rescue" in user_text
    assert "Scientific research must NEVER replace" in user_text
    assert "Level 5 – Extreme" in user_text
    assert "Previous Ice Rescue" in user_text
    assert "Choose a different location." in user_text


def test_health_endpoint_reports_generation_mode_and_model() -> None:
    stub = StubOllamaClient([], model="qwen3:8b")
    app = create_app(
        generator=MissionGenerator(ollama_client=stub, mode="hybrid"),
        store=MissionStore(),
    )
    body = TestClient(app).get("/health").json()
    assert body["generation_mode"] == "hybrid"
    assert body["llm_model"] == "qwen3:8b"


def test_whitespace_is_stripped_before_minimum_length_validation() -> None:
    padded_short_title = _valid_llm_mission(title="   Hi   ")
    with pytest.raises(ValueError):
        MissionContent.model_validate(padded_short_title)

    padded_short_overview = _valid_llm_mission(overview="       Too short       ")
    with pytest.raises(ValueError):
        MissionContent.model_validate(padded_short_overview)

    blank_list_entry = _valid_llm_mission()
    blank_list_entry["challenges"] = ["Valid hazard", "   "]
    with pytest.raises(ValueError):
        MissionContent.model_validate(blank_list_entry)


def test_mismatched_secondary_or_challenge_counts_retry_then_fallback() -> None:
    wrong_secondary_count = _valid_llm_mission(theme="Rescue", difficulty=4)
    # Level 4 expects 3 secondary objectives and 3 challenges; stub returns 2 and 2.
    wrong_challenge_count = _valid_llm_mission(theme="Rescue", difficulty=4)
    wrong_challenge_count["secondary_objectives"] = ["One", "Two", "Three"]

    stub = StubOllamaClient([wrong_secondary_count, wrong_challenge_count])
    gen = MissionGenerator(ollama_client=stub, mode="hybrid", llm_max_attempts=2, seed=4)

    result = gen.generate("rescue", 4)
    assert len(stub.calls) == 2
    assert "3 secondary_objectives and 3 challenges" in stub.calls[1][1]["content"]
    assert result["generation_source"] == "procedural"
    assert len(result["secondary_objectives"]) == 3
    assert len(result["challenges"]) == 3
    assert result["fallback_reason"] is not None
