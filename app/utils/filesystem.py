"""
Filesystem utilities for Forge of the Walrus.

This module contains helper functions for working with files
and directories. Every filesystem operation should go through
this module whenever possible.
"""

from __future__ import annotations

from pathlib import Path


def ensure_directory(path: Path) -> None:
    """
    Create a directory if it does not already exist.

    Args:
        path:
            Directory to create.
    """

    path.mkdir(parents=True, exist_ok=True)


def ensure_directories(paths: list[Path]) -> None:
    """
    Create multiple directories.

    Args:
        paths:
            List of directories to create.
    """

    for path in paths:
        ensure_directory(path)


def file_exists(path: Path) -> bool:
    """
    Check whether a file exists.

    Args:
        path:
            File path.

    Returns:
        True if the file exists.
    """

    return path.exists()