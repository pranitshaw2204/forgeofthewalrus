"""
Embedding data models.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class ChunkEmbedding:
    """
    Represents the embedding generated for a transcript chunk.
    """

    id: int

    start: float

    end: float

    text: str

    vector: list[float]

    @property
    def dimensions(self) -> int:
        """
        Number of embedding dimensions.
        """

        return len(self.vector)