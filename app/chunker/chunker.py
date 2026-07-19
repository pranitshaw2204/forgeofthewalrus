"""
Semantic transcript chunker.

Groups transcript segments into larger semantic chunks.
"""

from __future__ import annotations

import json
from pathlib import Path

from app.transcript import TranscriptLoader

from .models import TranscriptChunk


class Chunker:
    """
    Groups transcript segments into larger chunks.
    """

    def __init__(
        self,
        max_words: int = 120,
        max_duration: float = 12.0,
    ) -> None:

        self.max_words = max_words
        self.max_duration = max_duration

        self.loader = TranscriptLoader()

    def chunk(
        self,
        transcript_file: Path,
    ) -> Path:

        transcript = self.loader.load(
            transcript_file
        )

        chunks: list[TranscriptChunk] = []

        current_segments = []

        chunk_id = 0

        for segment in transcript.segments:

            current_segments.append(segment)

            words = sum(
                len(s.text.split())
                for s in current_segments
            )

            duration = (
                current_segments[-1].end
                - current_segments[0].start
            )

            if (
                words >= self.max_words
                or duration >= self.max_duration
            ):

                chunks.append(
                    self._build_chunk(
                        chunk_id,
                        current_segments,
                    )
                )

                chunk_id += 1
                current_segments = []

        if current_segments:

            chunks.append(
                self._build_chunk(
                    chunk_id,
                    current_segments,
                )
            )

        output_file = transcript_file.with_name(
            transcript_file.stem.replace(
                ".transcript",
                ""
            )
            + ".chunks.json"
        )

        with output_file.open(
            "w",
            encoding="utf-8",
        ) as file:

            json.dump(
                [
                    {
                        "id": chunk.id,
                        "start": chunk.start,
                        "end": chunk.end,
                        "duration": chunk.duration,
                        "word_count": chunk.word_count,
                        "text": chunk.text,
                    }
                    for chunk in chunks
                ],
                file,
                indent=4,
                ensure_ascii=False,
            )

        return output_file

    def _build_chunk(
        self,
        chunk_id: int,
        segments,
    ) -> TranscriptChunk:

        text = " ".join(
            segment.text
            for segment in segments
        ).strip()

        return TranscriptChunk(
            id=chunk_id,
            start=segments[0].start,
            end=segments[-1].end,
            text=text,
            word_count=len(text.split()),
        )