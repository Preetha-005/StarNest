"""Pydantic models for request validation, mission output, and API responses."""

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator

from app.config import (
    DIFFICULTY_BY_LEVEL,
    MAX_DIFFICULTY,
    MIN_DIFFICULTY,
    THEME_BY_ID,
    THEME_BY_NAME_LOWER,
    VALID_THEME_NAMES,
)


def normalize_and_validate_theme(value: object) -> str:
    """Validate and resolve a theme ID or display name to its canonical theme ID.

    Accepts either slug IDs (e.g. 'mystery-investigation') or display names
    (e.g. 'Mystery & Investigation'), ignoring leading/trailing whitespace and case.
    """
    if not isinstance(value, str):
        raise ValueError("Mission theme must be a non-empty text string.")

    cleaned = value.strip()
    if not cleaned:
        valid_list = ", ".join(VALID_THEME_NAMES)
        raise ValueError(f"Mission theme cannot be empty. Choose one of: {valid_list}.")

    lowered = cleaned.lower()
    if lowered in THEME_BY_ID:
        return lowered
    if lowered in THEME_BY_NAME_LOWER:
        return THEME_BY_NAME_LOWER[lowered].id

    valid_list = ", ".join(VALID_THEME_NAMES)
    raise ValueError(f"Invalid mission theme '{cleaned}'. Valid options are: {valid_list}.")


def validate_difficulty(value: object) -> int:
    """Validate that difficulty is an integer between 1 and 5 inclusive.

    Explicitly rejects booleans because bool subclasses int in Python.
    """
    if isinstance(value, bool) or not isinstance(value, int):
        raise ValueError(
            f"Difficulty must be a whole number between {MIN_DIFFICULTY} and {MAX_DIFFICULTY}."
        )
    if value < MIN_DIFFICULTY or value > MAX_DIFFICULTY:
        raise ValueError(
            f"Difficulty must be between {MIN_DIFFICULTY} and {MAX_DIFFICULTY} (received {value})."
        )
    return value


class MissionRequest(BaseModel):
    """Input payload for POST /api/missions/generate."""

    model_config = ConfigDict(extra="ignore")

    theme: str = Field(
        ...,
        description="Theme ID (e.g. 'exploration') or full theme name (e.g. 'Mystery & Investigation').",
        examples=["mystery-investigation"],
    )
    difficulty: int = Field(
        ...,
        description="Difficulty level from 1 (Beginner) to 5 (Extreme).",
        examples=[5],
    )

    @field_validator("theme", mode="before")
    @classmethod
    def check_theme(cls, value: object) -> str:
        if value is None:
            valid_list = ", ".join(VALID_THEME_NAMES)
            raise ValueError(f"Mission theme is required. Choose one of: {valid_list}.")
        return normalize_and_validate_theme(value)

    @field_validator("difficulty", mode="before")
    @classmethod
    def check_difficulty(cls, value: object) -> int:
        if value is None:
            raise ValueError(
                f"Threat level is required from {MIN_DIFFICULTY} to {MAX_DIFFICULTY}."
            )
        if isinstance(value, str) and not value.strip():
            raise ValueError(
                f"Difficulty level cannot be empty. Provide a whole number from {MIN_DIFFICULTY} to {MAX_DIFFICULTY}."
            )
        return validate_difficulty(value)


class MissionContent(BaseModel):
    """Validated structured mission brief produced by the generation engine."""

    mission_title: str = Field(min_length=3)
    mission_theme: str = Field(min_length=2)
    difficulty_level: int = Field(ge=MIN_DIFFICULTY, le=MAX_DIFFICULTY)
    mission_location: str = Field(min_length=3)
    mission_overview: str = Field(min_length=20)
    primary_objective: str = Field(min_length=10)
    secondary_objectives: list[str] = Field(min_length=1)
    challenges: list[str] = Field(min_length=1)
    plot_twist: str = Field(min_length=10)
    success_criteria: str = Field(min_length=10)

    @field_validator("difficulty_level", mode="before")
    @classmethod
    def reject_non_integer_difficulty(cls, value: object) -> int:
        return validate_difficulty(value)

    @field_validator(
        "mission_title",
        "mission_theme",
        "mission_location",
        "mission_overview",
        "primary_objective",
        "plot_twist",
        "success_criteria",
        mode="before",
    )
    @classmethod
    def strip_before_length_check(cls, value: object) -> object:
        if not isinstance(value, str):
            return value
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("Generated mission field cannot be blank.")
        return cleaned

    @field_validator("secondary_objectives", "challenges", mode="before")
    @classmethod
    def validate_list_items(cls, items: object) -> object:
        if not isinstance(items, list):
            return items
        cleaned: list[str] = []
        for item in items:
            if not isinstance(item, str):
                raise ValueError("List items must be text strings.")
            stripped = item.strip()
            if not stripped:
                raise ValueError("List items cannot be blank.")
            cleaned.append(stripped)
        if not cleaned:
            raise ValueError("List must contain at least one non-empty item.")
        return cleaned


class MissionResponse(MissionContent):
    """Full mission record returned by generation and history endpoints."""

    id: str
    theme_id: str
    scenario_id: str = ""
    difficulty_label: str
    word_count: int
    generation_source: Literal["llm", "procedural"] = "procedural"
    fallback_reason: str | None = None
    created_at: str


class ThemeInfo(BaseModel):
    """Single theme option returned by GET /api/themes."""

    id: str
    name: str
    icon: str
    description: str


class DifficultyInfo(BaseModel):
    """Single difficulty option returned alongside themes."""

    level: int
    label: str
    description: str


class ThemesResponse(BaseModel):
    """Response body for GET /api/themes."""

    themes: list[ThemeInfo]
    difficulties: list[DifficultyInfo]


class MissionHistoryResponse(BaseModel):
    """Response body for GET /api/missions/history."""

    count: int
    limit: int
    total_generated: int
    missions: list[MissionResponse]


class HealthResponse(BaseModel):
    """Response body for GET /health."""

    status: str
    app: str
    version: str
    generation_mode: str = "hybrid"
    llm_model: str = ""
    stored_missions: int
    total_generated: int


class ErrorDetail(BaseModel):
    """Single field-level validation detail."""

    field: str
    message: str


class ErrorResponse(BaseModel):
    """Consistent, user-friendly error envelope used across all error statuses."""

    error: str
    message: str
    details: list[ErrorDetail] = Field(default_factory=list)


def validate_matches_request(
    content: MissionContent,
    expected_theme_name: str,
    expected_difficulty: int,
) -> None:
    """Verify generated content matches requested theme, difficulty, and item counts.

    Never silently overwrite a mismatched theme, difficulty, or count to make an
    invalid LLM response appear valid.
    """
    actual_theme = content.mission_theme.strip().lower()
    expected_theme = expected_theme_name.strip().lower()
    if actual_theme != expected_theme:
        raise ValueError(
            f"Generated theme '{content.mission_theme}' did not match requested theme '{expected_theme_name}'."
        )
    if content.difficulty_level != expected_difficulty:
        raise ValueError(
            f"Generated difficulty {content.difficulty_level} did not match requested difficulty {expected_difficulty}."
        )

    diff_spec = DIFFICULTY_BY_LEVEL[expected_difficulty]
    if len(content.secondary_objectives) != diff_spec.secondary_count:
        raise ValueError(
            f"Expected {diff_spec.secondary_count} secondary objectives for Level {expected_difficulty}, "
            f"received {len(content.secondary_objectives)}."
        )
    if len(content.challenges) != diff_spec.challenge_count:
        raise ValueError(
            f"Expected {diff_spec.challenge_count} challenges for Level {expected_difficulty}, "
            f"received {len(content.challenges)}."
        )


def difficulty_label_for(level: int) -> str:
    """Helper returning the label for a validated difficulty level."""
    return DIFFICULTY_BY_LEVEL[level].label
