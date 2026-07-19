"""
Abstract base class for LLM providers.
"""

from __future__ import annotations

from abc import ABC
from abc import abstractmethod

from .models import LLMResponse


class LLMProvider(ABC):
    """
    Base interface implemented by every LLM backend.
    """

    @property
    @abstractmethod
    def provider_name(self) -> str:
        """
        Human-readable provider name.
        """

    @property
    @abstractmethod
    def model_name(self) -> str:
        """
        Name of the loaded model.
        """

    @abstractmethod
    def generate(
        self,
        prompt: str,
    ) -> LLMResponse:
        """
        Generate a response.
        """