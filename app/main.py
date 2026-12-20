"""FastAPI application entry point for StarNest – AI Mission Studio."""

from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, HTTPException, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles

from app.config import (
    APP_TITLE,
    APP_VERSION,
    DIFFICULTIES,
    HISTORY_DISPLAY_LIMIT,
    MAX_DIFFICULTY,
    MIN_DIFFICULTY,
    THEMES,
    VALID_THEME_NAMES,
)
from app.generator import MissionGenerationError, MissionGenerator
from app.schemas import (
    DifficultyInfo,
    ErrorDetail,
    ErrorResponse,
    HealthResponse,
    MissionHistoryResponse,
    MissionRequest,
    MissionResponse,
    ThemeInfo,
    ThemesResponse,
)
from app.store import MissionStore

BASE_DIR = Path(__file__).resolve().parent.parent
STATIC_DIR = BASE_DIR / "static"


def _clean_error_message(raw_message: str) -> str:
    prefix = "Value error, "
    if raw_message.startswith(prefix):
        return raw_message[len(prefix):]
    return raw_message


def _format_validation_error(exc: RequestValidationError) -> tuple[int, ErrorResponse]:
    """Translate FastAPI validation errors into a friendly, consistent response."""
    details: list[ErrorDetail] = []

    for err in exc.errors():
        err_type = err.get("type", "")
        if err_type == "json_invalid":
            return (
                status.HTTP_400_BAD_REQUEST,
                ErrorResponse(
                    error="Invalid JSON",
                    message="Request body must be valid JSON containing 'theme' and 'difficulty'.",
                    details=[],
                ),
            )

        loc = [str(part) for part in err.get("loc", ()) if part not in {"body", "query"}]
        field = ".".join(loc) if loc else "request"
        raw_msg = str(err.get("msg", "Invalid input."))

        if err_type == "missing" and field == "theme":
            message = f"Mission theme is required. Choose one of: {', '.join(VALID_THEME_NAMES)}."
        elif err_type == "missing" and field == "difficulty":
            message = (
                f"Difficulty level is required and must be a whole number from "
                f"{MIN_DIFFICULTY} to {MAX_DIFFICULTY}."
            )
        elif err_type == "missing" and field == "request":
            message = "Request body is required with 'theme' and 'difficulty' fields."
        else:
            message = _clean_error_message(raw_msg)

        details.append(ErrorDetail(field=field, message=message))

    primary = (
        details[0].message
        if len(details) == 1
        else "Please review the highlighted inputs and try again."
    )
    return (
        status.HTTP_422_UNPROCESSABLE_CONTENT,
        ErrorResponse(
            error="Validation failed",
            message=primary,
            details=details,
        ),
    )


def create_app(
    generator: MissionGenerator | None = None,
    store: MissionStore | None = None,
) -> FastAPI:
    """Create a FastAPI app instance with injectable generator and store."""
    application = FastAPI(
        title=APP_TITLE,
        version=APP_VERSION,
        description=(
            "Generate structured, unique sci-fi mission briefs tailored to a theme "
            "and difficulty level (1–5). Stores the last 5 missions in memory."
        ),
    )

    mission_generator = generator or MissionGenerator()
    mission_store = store or MissionStore()
    application.state.generator = mission_generator
    application.state.store = mission_store

    @application.middleware("http")
    async def add_security_headers(request: Request, call_next):
        response = await call_next(request)
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "DENY"
        response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
        if request.url.path == "/" or request.url.path.startswith("/static/"):
            response.headers["Cache-Control"] = "no-store"
        return response

    @application.exception_handler(RequestValidationError)
    async def validation_exception_handler(
        request: Request, exc: RequestValidationError
    ) -> JSONResponse:
        status_code, payload = _format_validation_error(exc)
        return JSONResponse(status_code=status_code, content=payload.model_dump())

    @application.exception_handler(HTTPException)
    async def http_exception_handler(
        request: Request, exc: HTTPException
    ) -> JSONResponse:
        label = "Not found" if exc.status_code == status.HTTP_404_NOT_FOUND else "Request error"
        return JSONResponse(
            status_code=exc.status_code,
            content=ErrorResponse(
                error=label,
                message=str(exc.detail),
                details=[],
            ).model_dump(),
        )

    @application.exception_handler(Exception)
    async def unhandled_exception_handler(
        request: Request, exc: Exception
    ) -> JSONResponse:
        return JSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content=ErrorResponse(
                error="Internal server error",
                message="Something unexpected went wrong while handling your request.",
                details=[],
            ).model_dump(),
        )

    @application.get("/health", response_model=HealthResponse, tags=["System"])
    def health_check() -> HealthResponse:
        """Check application availability and in-memory session counts."""
        return HealthResponse(
            status="ok",
            app=APP_TITLE,
            version=APP_VERSION,
            generation_mode=mission_generator.mode,
            llm_model=mission_generator.llm_model,
            stored_missions=mission_store.count(),
            total_generated=mission_store.total_generated(),
        )

    @application.get("/api/themes", response_model=ThemesResponse, tags=["Themes"])
    def get_themes() -> ThemesResponse:
        """Retrieve predefined mission themes and difficulty definitions."""
        themes = [
            ThemeInfo(
                id=item.id,
                name=item.name,
                icon=item.icon,
                description=item.description,
            )
            for item in THEMES
        ]
        difficulties = [
            DifficultyInfo(
                level=spec.level,
                label=spec.label,
                description=spec.description,
            )
            for spec in DIFFICULTIES
        ]
        return ThemesResponse(themes=themes, difficulties=difficulties)

    @application.post(
        "/api/missions/generate",
        response_model=MissionResponse,
        status_code=status.HTTP_201_CREATED,
        responses={
            400: {"model": ErrorResponse, "description": "Malformed JSON body"},
            422: {"model": ErrorResponse, "description": "Invalid theme or difficulty"},
            502: {"model": ErrorResponse, "description": "Generation engine error"},
        },
        tags=["Missions"],
    )
    def generate_mission_endpoint(payload: MissionRequest) -> MissionResponse | JSONResponse:
        """Generate a unique structured mission brief and store it on success."""
        recent_context = mission_store.get_history(limit=HISTORY_DISPLAY_LIMIT)
        try:
            mission = mission_generator.generate(
                theme=payload.theme,
                difficulty=payload.difficulty,
                recent_missions=recent_context,
            )
        except MissionGenerationError as exc:
            return JSONResponse(
                status_code=status.HTTP_502_BAD_GATEWAY,
                content=ErrorResponse(
                    error="Generation failed",
                    message=str(exc),
                    details=[],
                ).model_dump(),
            )

        stored = mission_store.add(mission)
        return MissionResponse(**stored)

    @application.get(
        "/api/missions/history",
        response_model=MissionHistoryResponse,
        tags=["Missions"],
    )
    def get_mission_history() -> MissionHistoryResponse:
        """Retrieve the last five successfully generated missions, newest first."""
        recent = mission_store.get_history(limit=HISTORY_DISPLAY_LIMIT)
        return MissionHistoryResponse(
            count=len(recent),
            limit=HISTORY_DISPLAY_LIMIT,
            total_generated=mission_store.total_generated(),
            missions=[MissionResponse(**item) for item in recent],
        )

    if STATIC_DIR.exists():
        application.mount(
            "/static",
            StaticFiles(directory=str(STATIC_DIR)),
            name="static",
        )

        @application.get("/", include_in_schema=False)
        def serve_index() -> FileResponse:
            return FileResponse(STATIC_DIR / "index.html")

    return application


app = create_app()
