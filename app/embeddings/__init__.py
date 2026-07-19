"""
Embedding generation package.
"""

from .embedder import Embedder
from .models import ChunkEmbedding

__all__ = [
    "Embedder",
    "ChunkEmbedding",
]