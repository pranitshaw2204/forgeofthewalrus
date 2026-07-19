"""
Speech transcription module.

Uses OpenAI Whisper to generate timestamped transcripts.
"""

from __future__ import annotations

import json
from pathlib import Path

from app.brain import ModelManager


class Transcriber:
    """
    Generates timestamped transcripts from speech audio.
    """

    def __init__(self) -> None:
        """
        Initialize the Whisper model.
        """

        self.device = ModelManager.device()

        self.model = ModelManager.whisper_model()

    def transcribe(
        self,
        audio_file: Path,
    ) -> Path:
        """
        Transcribe an audio file.

        Args:
            audio_file:
                WAV audio file.

        Returns:
            Path to the transcript JSON.
        """

        transcript_file = audio_file.with_suffix(
            ".transcript.json"
        )

        result = self.model.transcribe(
            str(audio_file),
            fp16=False,
            verbose=True,
        )

        transcript = {
            "model": ModelManager.WHISPER_MODEL_NAME,
            "device": self.device,
            "language": result.get("language"),
            "segments": [],
        }

        for segment in result["segments"]:

            transcript["segments"].append(
                {
                    "id": segment["id"],
                    "start": round(segment["start"], 3),
                    "end": round(segment["end"], 3),
                    "text": segment["text"].strip(),
                }
            )

        with transcript_file.open(
            "w",
            encoding="utf-8",
        ) as file:

            json.dump(
                transcript,
                file,
                indent=4,
                ensure_ascii=False,
            )

        return transcript_file