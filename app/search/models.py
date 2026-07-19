"""
Semantic search data models.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class SearchResult:
    """
    Represents a semantic search result.
    """

    id: int

    start: float

    end: float

    text: str

    score: float

    @property
    def duration(self) -> float:
        """
        Duration of the clip in seconds.
        """

        return self.end - self.start