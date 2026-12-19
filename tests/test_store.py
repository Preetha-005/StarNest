"""Unit tests for the thread-safe in-memory mission store."""

from __future__ import annotations

import threading

import pytest

from app.store import MissionStore


def _mission(idx: int) -> dict[str, object]:
    return {
        "id": f"m-{idx}",
        "mission_title": f"Mission {idx}",
        "mission_theme": "Exploration",
        "difficulty_level": (idx % 5) + 1,
        "mission_overview": f"Unique overview number {idx} for testing storage.",
    }


def test_empty_store_returns_empty_history() -> None:
    store = MissionStore()
    assert store.get_history() == []
    assert store.count() == 0
    assert store.total_generated() == 0
    assert store.get_by_id("unknown") is None


def test_history_returns_last_five_newest_first() -> None:
    store = MissionStore()
    for i in range(1, 8):
        store.add(_mission(i))

    history = store.get_history(limit=5)
    assert [m["id"] for m in history] == ["m-7", "m-6", "m-5", "m-4", "m-3"]
    assert store.count() == 7
    assert store.total_generated() == 7


def test_store_respects_max_size_capacity() -> None:
    store = MissionStore(max_size=3)
    for i in range(1, 6):
        store.add(_mission(i))

    assert store.count() == 3
    assert store.total_generated() == 5
    assert store.get_by_id("m-1") is None
    assert store.get_by_id("m-5") is not None


def test_store_returns_defensive_copies() -> None:
    store = MissionStore()
    original = _mission(1)
    returned = store.add(original)

    original["mission_title"] = "Mutated original"
    returned["mission_title"] = "Mutated returned"

    saved = store.get_by_id("m-1")
    assert saved is not None
    assert saved["mission_title"] == "Mission 1"


def test_store_rejects_invalid_limits() -> None:
    with pytest.raises(ValueError):
        MissionStore(max_size=0)
    with pytest.raises(ValueError):
        MissionStore().get_history(limit=0)


def test_store_is_thread_safe() -> None:
    store = MissionStore()
    threads = [
        threading.Thread(target=lambda n=i: store.add(_mission(n)))
        for i in range(40)
    ]
    for t in threads:
        t.start()
    for t in threads:
        t.join()

    assert store.count() == 40
    assert store.total_generated() == 40
    assert len(store.get_history(limit=5)) == 5
