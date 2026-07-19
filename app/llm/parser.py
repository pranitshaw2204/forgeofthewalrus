"""
Utilities for parsing LLM responses.
"""

from __future__ import annotations

import json
import re
from typing import Any


class LLMParser:
    """
    Parse structured output produced by language models.
    """

    @staticmethod
    def parse_json(text: str) -> dict[str, Any]:
        """
        Extract and parse the first JSON object found in the
        model response.

        Raises:
            ValueError:
                If no valid JSON object can be found.
        """

        text = text.strip()

        #
        # Direct JSON
        #

        try:
            return json.loads(text)

        except json.JSONDecodeError:
            pass

        #
        # ```json ... ```
        #

        fenced = re.search(
            r"```(?:json)?\s*(.*?)```",
            text,
            flags=re.DOTALL,
        )

        if fenced:

            try:
                return json.loads(
                    fenced.group(1)
                )

            except json.JSONDecodeError:
                pass

        #
        # First {...}
        #

        object_match = re.search(
            r"\{.*\}",
            text,
            flags=re.DOTALL,
        )

        if object_match:

            try:
                return json.loads(
                    object_match.group(0)
                )

            except json.JSONDecodeError:
                pass

        raise ValueError(
            "No valid JSON object found in LLM response."
        )