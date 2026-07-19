"""
Semantic vector index.

Builds and queries a FAISS index from transcript embeddings.
"""

from __future__ import annotations

import json
from pathlib import Path

import faiss
import numpy as np

from app.brain import ModelManager

from .models import SearchResult


class VectorIndex:
    """
    Semantic search over transcript embeddings.
    """

    def __init__(self) -> None:

        self.model = ModelManager.embedding_model()

        self.index = None

        self.metadata = []

    def build(
        self,
        embeddings_file: Path,
    ) -> None:
        """
        Build the FAISS index.
        """

        with embeddings_file.open(
            "r",
            encoding="utf-8",
        ) as file:

            data = json.load(file)

        vectors = []

        self.metadata = []

        for item in data:

            vectors.append(item["vector"])

            self.metadata.append(item)

        matrix = np.array(
            vectors,
            dtype=np.float32,
        )

        dimension = matrix.shape[1]

        self.index = faiss.IndexFlatIP(
            dimension
        )

        self.index.add(matrix)

        print(
            f"Indexed {len(self.metadata)} chunks."
        )

    def search(
        self,
        query: str,
        top_k: int = 5,
    ) -> list[SearchResult]:
        """
        Perform semantic search.
        """

        if self.index is None:

            raise RuntimeError(
                "Index has not been built."
            )

        query_vector = self.model.encode(
            query,
            normalize_embeddings=True,
        )

        query_vector = np.array(
            [query_vector],
            dtype=np.float32,
        )

        scores, indices = self.index.search(
            query_vector,
            top_k,
        )

        results = []

        for score, index in zip(
            scores[0],
            indices[0],
        ):

            chunk = self.metadata[index]

            results.append(
                SearchResult(
                    id=chunk["id"],
                    start=chunk["start"],
                    end=chunk["end"],
                    text=chunk["text"],
                    score=float(score),
                )
            )

        return results