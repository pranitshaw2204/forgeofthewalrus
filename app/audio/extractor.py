"""
Audio extraction module.

Extracts a mono 16 kHz WAV file from a video using FFmpeg.
"""

from __future__ import annotations

import subprocess
from pathlib import Path

from app.utils.ffmpeg import find_ffmpeg


class AudioExtractor:
    """
    Extracts speech audio from video files.
    """

    def __init__(self) -> None:
        self.ffmpeg = find_ffmpeg()

    def extract(self, video_file: Path) -> Path:
        """
        Extract audio from a video.

        Args:
            video_file:
                Path to the source video.

        Returns:
            Path to the extracted WAV file.

        Raises:
            RuntimeError:
                If FFmpeg fails.
        """

        temp_directory = Path("temp")
        temp_directory.mkdir(exist_ok=True)

        output_file = (
            temp_directory /
            f"{video_file.stem}.wav"
        )

        command = [
            str(self.ffmpeg),
            "-y",
            "-i",
            str(video_file),
            "-vn",
            "-ac",
            "1",
            "-ar",
            "16000",
            "-acodec",
            "pcm_s16le",
            str(output_file),
        ]

        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
        )

        if result.returncode != 0:
            raise RuntimeError(result.stderr)

        return output_file