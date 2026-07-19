"""
Models used by the clip analyzer.
"""

from __future__ import annotations

from dataclasses import dataclass

from app.search.models import SearchResult


@dataclass(slots=True)
class ClipAnalysis:
    """
    Editorial analysis of a search result.
    """

    result: SearchResult

    editorial_score: float

    reasoning: str

    @property
    def normalized_editorial_score(self) -> float:
        """
        Editorial score normalized to 0-1.
        """

        return self.editorial_score / 10.0

    @property
    def final_score(self) -> float:
        """
        Combined semantic/editorial score.
        """

        return (
            self.result.score * 0.40
            + self.normalized_editorial_score * 0.60
        )