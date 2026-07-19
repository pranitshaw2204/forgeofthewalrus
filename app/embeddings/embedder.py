"""
Semantic embedding generator.

Generates vector embeddings for transcript chunks.
"""

from __future__ import annotations

import json
from pathlib import Path

from app.brain import ModelManager
from app.chunker.models import TranscriptChunk

from .models import ChunkEmbedding


class Embedder:
    """
    Generates semantic embeddings for transcript chunks.
    """

    def __init__(self) -> None:

        self.model = ModelManager.embedding_model()

    def generate(
        self,
        chunk_file: Path,
    ) -> Path:
        """
        Generate embeddings for every chunk.

        Args:
            chunk_file:
                Path to chunks.json

        Returns:
            Path to embeddings.json
        """

        with chunk_file.open(
            "r",
            encoding="utf-8",
        ) as file:

            data = json.load(file)

        chunks: list[TranscriptChunk] = []

        for item in data:

            chunks.append(
                TranscriptChunk(
                    id=item["id"],
                    start=item["start"],
                    end=item["end"],
                    text=item["text"],
                    word_count=item["word_count"],
                )
            )

        embeddings: list[ChunkEmbedding] = []

        print(f"Generating embeddings for {len(chunks)} chunks...")

        for chunk in chunks:

            vector = self.model.encode(
                chunk.text,
                normalize_embeddings=True,
            )

            embeddings.append(
                ChunkEmbedding(
                    id=chunk.id,
                    start=chunk.start,
                    end=chunk.end,
                    text=chunk.text,
                    vector=vector.tolist(),
                )
            )

        output_file = chunk_file.with_name(
            chunk_file.stem.replace(
                ".chunks",
                "",
            )
            + ".embeddings.json"
        )

        with output_file.open(
            "w",
            encoding="utf-8",
        ) as file:

            json.dump(
                [
                    {
                        "id": embedding.id,
                        "start": embedding.start,
                        "end": embedding.end,
                        "text": embedding.text,
                        "vector": embedding.vector,
                    }
                    for embedding in embeddings
                ],
                file,
                indent=4,
                ensure_ascii=False,
            )

        return output_file