"""
FFmpeg discovery utilities.

Provides a single place for locating the FFmpeg executable.
"""

from __future__ import annotations

import shutil
from pathlib import Path


def find_ffmpeg() -> Path:
    """
    Locate the FFmpeg executable.

    Returns:
        Path to ffmpeg.exe.

    Raises:
        FileNotFoundError:
            If FFmpeg cannot be located.
    """

    executable = shutil.which("ffmpeg")

    if executable:
        return Path(executable)

    winget_path = Path(
        r"C:\Users\user\AppData\Local\Microsoft\WinGet\Packages"
        r"\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe"
        r"\ffmpeg-8.1.2-full_build\bin\ffmpeg.exe"
    )

    if winget_path.exists():
        return winget_path

    raise FileNotFoundError(
        "FFmpeg could not be found."
    )