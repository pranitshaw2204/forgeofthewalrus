"""
Global Forge configuration.

All application-wide settings should live here.
"""

from __future__ import annotations

from pathlib import Path


class Settings:
    """
    Global application settings.
    """

    #
    # Directories
    #

    DOWNLOAD_DIRECTORY = Path("downloads")

    TEMP_DIRECTORY = Path("temp")

    PROJECT_DIRECTORY = Path("projects")

    #
    # Whisper
    #

    WHISPER_MODEL = "medium"

    #
    # Embeddings
    #

    EMBEDDING_MODEL = "BAAI/bge-small-en-v1.5"

    #
    # Ollama
    #

    OLLAMA_HOST = "http://localhost:11434"

    OLLAMA_MODEL = "qwen3:8b"

    #
    # Search
    #

    DEFAULT_TOP_K = 5

    #
    # Chunking
    #

    TARGET_WORDS_PER_CHUNK = 150

    MIN_WORDS_PER_CHUNK = 60

    MAX_WORDS_PER_CHUNK = 220