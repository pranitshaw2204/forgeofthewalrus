"""
High-level interface for interacting with language models.
"""

from __future__ import annotations

from .models import LLMResponse
from .ollama_provider import OllamaProvider
from .provider import LLMProvider


class LLMClient:
    """
    High-level wrapper around an LLM provider.

    Future responsibilities:

    - Retry failed requests
    - JSON extraction
    - Provider selection
    - Prompt logging
    - Response caching
    """

    def __init__(
        self,
        provider: LLMProvider | None = None,
    ) -> None:

        self.provider = (
            provider
            if provider is not None
            else OllamaProvider()
        )

    def generate(
        self,
        prompt: str,
    ) -> LLMResponse:
        """
        Generate a response from the configured provider.
        """

        return self.provider.generate(prompt)