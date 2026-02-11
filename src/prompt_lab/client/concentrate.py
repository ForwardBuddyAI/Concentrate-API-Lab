"""Concentrate API client - uses Concentrate's native /v1/responses endpoint."""

import time
from dataclasses import dataclass
from typing import Any, Optional

import httpx

from prompt_lab.config import CONCENTRATE_API_KEY, CONCENTRATE_BASE_URL


@dataclass
class CompletionResult:
    """Result of a chat completion call."""

    content: str
    model: str
    provider: str
    usage: Optional[dict] = None
    finish_reason: Optional[str] = None
    latency_ms: Optional[float] = None


class ConcentrateClient:
    """
    Client for the Concentrate API.
    Uses POST /v1/responses/ (Concentrate's native format, not OpenAI chat/completions).
    """

    def __init__(
        self,
        api_key: Optional[str] = None,
        base_url: Optional[str] = None,
    ):
        self._api_key = api_key or CONCENTRATE_API_KEY
        self._base_url = (base_url or CONCENTRATE_BASE_URL).rstrip("/")
        self._responses_url = f"{self._base_url}/v1/responses"

    def complete(
        self,
        model: str,
        messages: list[dict[str, str]],
        temperature: float = 0.7,
        max_tokens: int = 1024,
    ) -> CompletionResult:
        """
        Send a request to Concentrate's Create Response endpoint.
        messages: list of {"role": "user"|"assistant", "content": "..."}
        For simplicity, we use the last user message as input (stateless).
        """
        # Get the last user message, or concat all for context
        user_content = ""
        for m in messages:
            if m.get("role") == "user" and m.get("content"):
                user_content = m["content"]
        if not user_content:
            user_content = str(messages[-1].get("content", "")) if messages else ""

        payload: dict[str, Any] = {
            "model": model,
            "input": user_content,
            "stream": False,
            "temperature": temperature,
            "max_output_tokens": max_tokens,
        }

        headers = {
            "Authorization": f"Bearer {self._api_key}",
            "Content-Type": "application/json",
        }

        start = time.perf_counter()
        with httpx.Client(timeout=60.0) as client:
            response = client.post(
                self._responses_url,
                json=payload,
                headers=headers,
            )
        elapsed_ms = (time.perf_counter() - start) * 1000

        response.raise_for_status()
        data = response.json()

        content = self._extract_text(data)
        usage = self._extract_usage(data)
        stop_reason = data.get("stop_reason")

        return CompletionResult(
            content=content,
            model=data.get("model", model),
            provider=self._infer_provider(model),
            usage=usage,
            finish_reason=stop_reason,
            latency_ms=elapsed_ms,
        )

    def _extract_text(self, data: dict) -> str:
        """Extract assistant text from Concentrate response output."""
        output = data.get("output") or []
        for item in output:
            if item.get("type") == "message" and isinstance(item.get("content"), list):
                for block in item["content"]:
                    if block.get("type") == "output_text" and block.get("text"):
                        return block["text"]
        return ""

    def _extract_usage(self, data: dict) -> Optional[dict]:
        """Extract token usage from response."""
        usage = data.get("usage")
        if not usage:
            return None
        return {
            "prompt_tokens": usage.get("input_tokens", 0),
            "completion_tokens": usage.get("output_tokens", 0),
            "total_tokens": usage.get("total_tokens", 0),
        }

    def _infer_provider(self, model: str) -> str:
        """Infer provider from model ID for display."""
        m = model.lower()
        if "gpt" in m or "o1" in m:
            return "OpenAI"
        if "claude" in m:
            return "Anthropic"
        if "gemini" in m:
            return "Google"
        return "Unknown"
