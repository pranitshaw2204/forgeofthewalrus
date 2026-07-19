"""
Transcript data models.

Provides strongly typed representations of transcript data.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(slots=True)
class TranscriptSegment:
    """
    Represents a single transcript segment.
    """

    id: int
    start: float
    end: float
    text: str

    @property
    def duration(self) -> float:
        """
        Duration of the segment in seconds.
        """

        return self.end - self.start


@dataclass(slots=True)
class Transcript:
    """
    Complete transcript.
    """

    model: str
    device: str
    language: str

    segments: list[TranscriptSegment]