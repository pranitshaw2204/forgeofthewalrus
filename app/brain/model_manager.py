"""
Central AI model manager.

Loads and caches every AI model used by Forge.
"""

from __future__ import annotations

import torch
import whisper
from sentence_transformers import SentenceTransformer


class ModelManager:
    """
    Loads and caches AI models.

    Every model is loaded only once per process.
    """

    _whisper_model = None
    _embedding_model = None
    _device = None

    WHISPER_MODEL_NAME = "medium"

    EMBEDDING_MODEL_NAME = "BAAI/bge-small-en-v1.5"

    @classmethod
    def device(cls) -> str:
        """
        Return the device Forge should use.
        """

        if cls._device is None:
            cls._device = (
                "cuda"
                if torch.cuda.is_available()
                else "cpu"
            )

        return cls._device

    @classmethod
    def whisper_model(cls):

        if cls._whisper_model is None:

            print()
            print("=" * 60)
            print(
                f"Loading Whisper model ({cls.WHISPER_MODEL_NAME})..."
            )

            device = cls.device()

            print(f"Using device: {device}")
            print("=" * 60)

            cls._whisper_model = whisper.load_model(
                cls.WHISPER_MODEL_NAME,
                device=device,
            )

            print("Whisper model loaded.")
            print("=" * 60)

        return cls._whisper_model

    @classmethod
    def embedding_model(cls):

        if cls._embedding_model is None:

            print()
            print("=" * 60)
            print(
                f"Loading embedding model ({cls.EMBEDDING_MODEL_NAME})..."
            )
            print("=" * 60)

            cls._embedding_model = SentenceTransformer(
                cls.EMBEDDING_MODEL_NAME,
            )

            print("Embedding model loaded.")
            print("=" * 60)

        return cls._embedding_model