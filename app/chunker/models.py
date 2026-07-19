"""
Semantic chunk data models.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class TranscriptChunk:
    """
    Represents a semantically grouped section of a transcript.
    """

    id: int

    start: float

    end: float

    text: str

    word_count: int

    @property
    def duration(self) -> float:
        """
        Duration of the chunk in seconds.
        """

        return self.end - self.start