"""
Transcript loader.

Loads transcript JSON files into strongly typed models.
"""

from __future__ import annotations

import json
from pathlib import Path

from .models import Transcript
from .models import TranscriptSegment


class TranscriptLoader:
    """
    Loads transcript JSON files.
    """

    def load(
        self,
        transcript_file: Path,
    ) -> Transcript:
        """
        Load a transcript JSON file.

        Args:
            transcript_file:
                Path to the transcript JSON.

        Returns:
            Transcript object.
        """

        with transcript_file.open(
            "r",
            encoding="utf-8",
        ) as file:

            data = json.load(file)

        segments = []

        for segment in data["segments"]:

            segments.append(
                TranscriptSegment(
                    id=segment["id"],
                    start=segment["start"],
                    end=segment["end"],
                    text=segment["text"],
                )
            )

        return Transcript(
            model=data["model"],
            device=data.get("device", "unknown"),
            language=data["language"],
            segments=segments,
        )