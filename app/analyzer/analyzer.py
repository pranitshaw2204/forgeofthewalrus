"""
LLM-powered clip analyzer.
"""

from __future__ import annotations

from app.llm import LLMClient
from app.llm import LLMParser
from app.prompts import PromptManager
from app.search.models import SearchResult

from .models import ClipAnalysis


class Analyzer:
    """
    Uses an LLM to evaluate candidate clips.
    """

    def __init__(self) -> None:

        self.llm = LLMClient()

        self.prompt = PromptManager.load(
            "rerank_v1.txt"
        )

    def analyze(
        self,
        result: SearchResult,
    ) -> ClipAnalysis:
        """
        Analyze one search result.
        """

        prompt = self.prompt.replace(
            "{{TRANSCRIPT}}",
            result.text,
        )

        response = self.llm.generate(
            prompt,
        )

        print()
        print("=" * 60)
        print(response.text)
        print("=" * 60)
        print()

        data = LLMParser.parse_json(
            response.text,
        )

        return ClipAnalysis(
            result=result,
            editorial_score=float(
                data["editorial_score"]
            ),
            reasoning=data["reasoning"],
        )