"""Lightweight HTTP client for local Ollama `/api/chat` structured generation."""

from __future__ import annotations

import json
from typing import Any, Sequence

import httpx

from app.config import (
    OLLAMA_BASE_URL,
    OLLAMA_CONNECT_TIMEOUT_SECONDS,
    OLLAMA_MODEL,
    OLLAMA_NUM_PREDICT,
    OLLAMA_TEMPERATURE,
    OLLAMA_THINK,
    OLLAMA_TIMEOUT_SECONDS,
    OLLAMA_TOP_P,
)


class OllamaUnavailableError(RuntimeError):
    """Raised when Ollama is unreachable, times out, or the model is missing.

    Callers should NOT retry these errors repeatedly; switch straight to fallback.
    """


class OllamaResponseError(RuntimeError):
    """Raised when Ollama replies with empty or invalid JSON content."""


class OllamaClient:
    """Thin backend-only wrapper around Ollama's local REST API."""

    def __init__(
        self,
        base_url: str = OLLAMA_BASE_URL,
        model: str = OLLAMA_MODEL,
        timeout_seconds: float = OLLAMA_TIMEOUT_SECONDS,
        connect_timeout_seconds: float = OLLAMA_CONNECT_TIMEOUT_SECONDS,
        temperature: float = OLLAMA_TEMPERATURE,
        top_p: float = OLLAMA_TOP_P,
        num_predict: int = OLLAMA_NUM_PREDICT,
        think: bool = OLLAMA_THINK,
        http_client: httpx.Client | None = None,
    ) -> None:
        self.base_url = base_url.rstrip("/")
        self.model = model
        self.timeout = httpx.Timeout(
            connect=connect_timeout_seconds,
            read=timeout_seconds,
            write=10.0,
            pool=5.0,
        )
        self.temperature = temperature
        self.top_p = top_p
        self.num_predict = num_predict
        self.think = think
        self._injected_client = http_client

    def chat_json(
        self,
        messages: Sequence[dict[str, str]],
        json_schema: dict[str, Any],
    ) -> dict[str, Any]:
        """Call `/api/chat` with streaming disabled and structured JSON schema output."""
        url = f"{self.base_url}/api/chat"
        payload = {
            "model": self.model,
            "messages": list(messages),
            "stream": False,
            "think": self.think,
            "format": json_schema,
            "options": {
                "temperature": self.temperature,
                "top_p": self.top_p,
                "num_predict": self.num_predict,
            },
        }

        try:
            if self._injected_client is not None:
                response = self._injected_client.post(url, json=payload, timeout=self.timeout)
            else:
                with httpx.Client(timeout=self.timeout) as client:
                    response = client.post(url, json=payload)
        except httpx.TimeoutException as exc:
            raise OllamaUnavailableError(
                f"Local Ollama request timed out for model '{self.model}'."
            ) from exc
        except httpx.RequestError as exc:
            raise OllamaUnavailableError(
                "Local Ollama server is unavailable."
            ) from exc

        if response.status_code == 404:
            raise OllamaUnavailableError(
                f"Ollama model '{self.model}' is not available locally."
            )
        if response.status_code >= 500:
            raise OllamaUnavailableError(
                f"Local Ollama server returned HTTP {response.status_code}."
            )
        if response.status_code >= 400:
            raise OllamaUnavailableError(
                f"Local Ollama rejected the request (HTTP {response.status_code})."
            )

        try:
            envelope = response.json()
        except ValueError as exc:
            raise OllamaResponseError("Ollama returned non-JSON HTTP response.") from exc

        if not isinstance(envelope, dict):
            raise OllamaResponseError("Ollama HTTP response was not a JSON object.")

        if envelope.get("error"):
            err_msg = str(envelope["error"])
            if "not found" in err_msg.lower():
                raise OllamaUnavailableError(
                    f"Ollama model '{self.model}' is not available locally."
                )
            raise OllamaResponseError(f"Ollama returned error: {err_msg}")

        message = envelope.get("message")
        raw_content = message.get("content") if isinstance(message, dict) else None
        if not isinstance(raw_content, str) or not raw_content.strip():
            raise OllamaResponseError("Ollama returned an empty mission response.")

        try:
            parsed = json.loads(raw_content)
        except ValueError as exc:
            raise OllamaResponseError("Ollama returned invalid JSON mission content.") from exc

        if not isinstance(parsed, dict):
            raise OllamaResponseError("Ollama mission content must be a JSON object.")

        return parsed
