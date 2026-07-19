"""
Project data models.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass(slots=True)
class Project:
    """
    Represents a Forge project.
    """

    id: str

    root: Path

    video: Path

    metadata: Path

    audio: Path

    transcript: Path

    chunks: Path

    embeddings: Path

    index: Path