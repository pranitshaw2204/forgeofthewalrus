"""
Ollama implementation of the LLM provider interface.
"""

from __future__ import annotations

import requests

from .models import LLMResponse
from .provider import LLMProvider


class OllamaProvider(LLMProvider):
    """
    LLM provider backed by a local Ollama server.
    """

    def __init__(
        self,
        model_name: str = "qwen3:8b",
        host: str = "http://localhost:11434",
    ) -> None:

        self._model_name = model_name
        self.host = host.rstrip("/")

    @property
    def provider_name(self) -> str:

        return "ollama"

    @property
    def model_name(self) -> str:

        return self._model_name

    def generate(
        self,
        prompt: str,
    ) -> LLMResponse:
        """
        Generate a response using Ollama.
        """

        response = requests.post(
            f"{self.host}/api/generate",
            json={
                "model": self._model_name,
                "prompt": prompt,
                "stream": False,

                # Disable Qwen3 thinking mode
                "think": False,

                "options": {
                    "temperature": 0.2,
                    "top_p": 0.9,
                    "num_predict": 128,
                },
            },
            timeout=600,
        )

        response.raise_for_status()

        data = response.json()

        print()
        print("=" * 60)
        print(data)
        print("=" * 60)
        print()

        text = (
            data.get("response")
            or data.get("message", {}).get("content", "")
        )

        return LLMResponse(
            text=text.strip(),
            provider=self.provider_name,
            model=self.model_name,
            prompt_tokens=data.get("prompt_eval_count"),
            completion_tokens=data.get("eval_count"),
            total_tokens=(
                (data.get("prompt_eval_count") or 0)
                + (data.get("eval_count") or 0)
            ),
        )