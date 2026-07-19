"""
Models used by the LLM subsystem.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class LLMResponse:
    """
    Response returned by an LLM.
    """

    text: str

    provider: str

    model: str

    prompt_tokens: int | None = None

    completion_tokens: int | None = None

    total_tokens: int | None = None