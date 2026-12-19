"""Thread-safe in-memory storage for generated StarNest missions."""

from __future__ import annotations

import threading
from copy import deepcopy

from app.config import HISTORY_DISPLAY_LIMIT, MAX_STORED_MISSIONS


class MissionStore:
    """List-backed in-memory mission store with newest-first history retrieval.

    Data is intentionally kept in memory and resets when the server restarts.
    """

    def __init__(self, max_size: int = MAX_STORED_MISSIONS) -> None:
        if max_size < 1:
            raise ValueError("max_size must be at least 1.")
        self._missions: list[dict[str, object]] = []
        self._max_size = max_size
        self._total_generated = 0
        self._lock = threading.Lock()

    def add(self, mission: dict[str, object]) -> dict[str, object]:
        """Store a successfully generated mission and return a defensive copy."""
        record = deepcopy(mission)
        with self._lock:
            self._missions.append(record)
            self._total_generated += 1
            if len(self._missions) > self._max_size:
                overflow = len(self._missions) - self._max_size
                del self._missions[:overflow]
        return deepcopy(record)

    def get_history(self, limit: int = HISTORY_DISPLAY_LIMIT) -> list[dict[str, object]]:
        """Return the most recent missions, newest first."""
        if limit < 1:
            raise ValueError("limit must be at least 1.")
        with self._lock:
            recent_slice = self._missions[-limit:]
            return [deepcopy(item) for item in reversed(recent_slice)]

    def get_by_id(self, mission_id: str) -> dict[str, object] | None:
        """Look up a single mission in the current session by ID."""
        with self._lock:
            for item in reversed(self._missions):
                if item.get("id") == mission_id:
                    return deepcopy(item)
        return None

    def count(self) -> int:
        """Return the number of missions currently stored in memory."""
        with self._lock:
            return len(self._missions)

    def total_generated(self) -> int:
        """Return total missions saved since startup or last clear."""
        with self._lock:
            return self._total_generated

    def clear(self) -> None:
        """Clear stored missions and counters (useful in tests)."""
        with self._lock:
            self._missions.clear()
            self._total_generated = 0
