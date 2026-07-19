"""
Prompt loading utilities.
"""

from __future__ import annotations

from pathlib import Path


class PromptManager:
    """
    Loads prompt templates from disk.
    """

    ROOT = Path(__file__).parent

    @classmethod
    def load(
        cls,
        filename: str,
    ) -> str:
        """
        Load a prompt template.

        Args:
            filename:
                Prompt filename.

        Returns:
            Prompt text.
        """

        path = cls.ROOT / filename

        return path.read_text(
            encoding="utf-8",
        )