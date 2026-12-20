"""Application settings, predefined themes, and difficulty specifications."""

from __future__ import annotations

import os
from dataclasses import dataclass

from dotenv import load_dotenv

load_dotenv()


def _get_int_env(name: str, default: int, minimum: int = 1) -> int:
    raw = os.getenv(name)
    if raw is None or not raw.strip():
        return default
    try:
        value = int(raw.strip())
    except ValueError:
        return default
    return max(minimum, value)


def _get_float_env(name: str, default: float, minimum: float = 0.0) -> float:
    raw = os.getenv(name)
    if raw is None or not raw.strip():
        return default
    try:
        value = float(raw.strip())
    except ValueError:
        return default
    return max(minimum, value)


def _get_str_env(name: str, default: str) -> str:
    raw = os.getenv(name)
    if raw is None or not raw.strip():
        return default
    return raw.strip()


APP_TITLE = "StarNest – AI Mission Studio"
APP_VERSION = "2.1.0"

MIN_DIFFICULTY = 1
MAX_DIFFICULTY = 5

HISTORY_DISPLAY_LIMIT = _get_int_env("HISTORY_DISPLAY_LIMIT", 5, minimum=1)
MAX_STORED_MISSIONS = _get_int_env("MAX_STORED_MISSIONS", 200, minimum=5)
GENERATION_MAX_RETRIES = _get_int_env("GENERATION_MAX_RETRIES", 24, minimum=1)

# Hybrid generation & local Ollama settings
GENERATION_MODE = _get_str_env("GENERATION_MODE", "hybrid").lower()
if GENERATION_MODE not in {"hybrid", "procedural"}:
    GENERATION_MODE = "hybrid"

OLLAMA_BASE_URL = _get_str_env("OLLAMA_BASE_URL", "http://localhost:11434").rstrip("/")
OLLAMA_MODEL = _get_str_env("OLLAMA_MODEL", "qwen3:8b")
OLLAMA_TIMEOUT_SECONDS = _get_float_env("OLLAMA_TIMEOUT_SECONDS", 45.0, minimum=1.0)
OLLAMA_CONNECT_TIMEOUT_SECONDS = _get_float_env("OLLAMA_CONNECT_TIMEOUT_SECONDS", 3.0, minimum=0.5)
OLLAMA_TEMPERATURE = _get_float_env("OLLAMA_TEMPERATURE", 0.85, minimum=0.0)
OLLAMA_TOP_P = _get_float_env("OLLAMA_TOP_P", 0.9, minimum=0.1)
OLLAMA_NUM_PREDICT = _get_int_env("OLLAMA_NUM_PREDICT", 1024, minimum=128)
OLLAMA_THINK = _get_str_env("OLLAMA_THINK", "false").lower() in {"1", "true", "yes"}
LLM_MAX_ATTEMPTS = _get_int_env("LLM_MAX_ATTEMPTS", 2, minimum=1)


@dataclass(frozen=True)
class ThemeSpec:
    """Metadata describing one predefined mission theme."""

    id: str
    name: str
    icon: str
    description: str


@dataclass(frozen=True)
class DifficultySpec:
    """Metadata and scaling parameters for a difficulty level (1–5)."""

    level: int
    label: str
    description: str
    secondary_count: int
    challenge_count: int
    complexity_tier: str  # "simple" | "moderate" | "complex"
    stakes_note: str
    pressure_note: str


THEMES: tuple[ThemeSpec, ...] = (
    ThemeSpec(
        id="exploration",
        name="Exploration",
        icon="compass",
        description="Discover unknown planets, mysterious galaxies, ancient civilizations and unexplored regions of space.",
    ),
    ThemeSpec(
        id="rescue",
        name="Rescue",
        icon="lifebuoy",
        description="Save missing astronauts, stranded explorers, endangered colonies or trapped spacecraft crews.",
    ),
    ThemeSpec(
        id="mystery-investigation",
        name="Mystery & Investigation",
        icon="search",
        description="Investigate unexplained signals, missing crews, abandoned spacecraft and unusual space incidents.",
    ),
    ThemeSpec(
        id="survival",
        name="Survival",
        icon="shield-alert",
        description="Survive extreme environments, equipment failures, resource shortages and cosmic disasters.",
    ),
    ThemeSpec(
        id="combat-defense",
        name="Combat & Defense",
        icon="crosshair",
        description="Protect colonies, defend spacecraft and overcome hostile threats.",
    ),
    ThemeSpec(
        id="recovery",
        name="Recovery",
        icon="package",
        description="Retrieve lost technology, ancient artifacts, valuable resources or missing scientific equipment.",
    ),
    ThemeSpec(
        id="diplomacy-first-contact",
        name="Diplomacy & First Contact",
        icon="radio",
        description="Establish communication with alien civilizations, negotiate agreements and prevent conflicts.",
    ),
    ThemeSpec(
        id="scientific-discovery",
        name="Scientific Discovery",
        icon="flask",
        description="Investigate unknown organisms, cosmic anomalies, unusual scientific phenomena and experimental technologies.",
    ),
)

THEME_BY_ID: dict[str, ThemeSpec] = {theme.id: theme for theme in THEMES}
THEME_BY_NAME_LOWER: dict[str, ThemeSpec] = {
    theme.name.lower(): theme for theme in THEMES
}
VALID_THEME_IDS: tuple[str, ...] = tuple(theme.id for theme in THEMES)
VALID_THEME_NAMES: tuple[str, ...] = tuple(theme.name for theme in THEMES)

DIFFICULTIES: tuple[DifficultySpec, ...] = (
    DifficultySpec(
        level=1,
        label="Beginner",
        description="Simple objectives, safe environments, minimal obstacles and straightforward solutions.",
        secondary_count=1,
        challenge_count=1,
        complexity_tier="simple",
        stakes_note="Conditions are calm and predictable, giving your crew plenty of room to complete the task methodically.",
        pressure_note="No strict deadline applies, and standard backup support remains available throughout.",
    ),
    DifficultySpec(
        level=2,
        label="Easy",
        description="Minor complications, basic problem-solving and manageable challenges.",
        secondary_count=2,
        challenge_count=2,
        complexity_tier="simple",
        stakes_note="Minor technical and environmental complications require steady coordination and basic problem-solving.",
        pressure_note="Plan to wrap up before the next routine communications window rotates out of range.",
    ),
    DifficultySpec(
        level=3,
        label="Moderate",
        description="Multiple obstacles, limited resources and strategic decisions.",
        secondary_count=2,
        challenge_count=2,
        complexity_tier="moderate",
        stakes_note="Supplies are limited and competing priorities force careful planning before each major step.",
        pressure_note="Conditions are worsening gradually, leaving a narrow but manageable window to finish cleanly.",
    ),
    DifficultySpec(
        level=4,
        label="Hard",
        description="Complex objectives, dangerous environments, time constraints and unexpected complications.",
        secondary_count=3,
        challenge_count=3,
        complexity_tier="complex",
        stakes_note="The environment is actively hazardous, and interconnected setbacks leave very little margin for error.",
        pressure_note="A strict countdown is running, so every delay raises the risk to both crew and mission assets.",
    ),
    DifficultySpec(
        level=5,
        label="Extreme",
        description="Multiple interconnected challenges, critical resource limitations, difficult decisions and significant consequences.",
        secondary_count=3,
        challenge_count=3,
        complexity_tier="complex",
        stakes_note="Resources are at critical lows, and difficult strategic choices carry lasting consequences for everyone involved.",
        pressure_note="Immediate action is required under severe time pressure with no fleet backup available in time.",
    ),
)

DIFFICULTY_BY_LEVEL: dict[int, DifficultySpec] = {
    spec.level: spec for spec in DIFFICULTIES
}
