"""
Forge processing pipeline.

Coordinates every processing stage.
"""

from __future__ import annotations

from pathlib import Path

from app.audio import AudioExtractor
from app.chunker import Chunker
from app.downloader import Downloader
from app.embeddings import Embedder
from app.search import VectorIndex
from app.transcriber import Transcriber


class Pipeline:
    """
    High-level Forge pipeline.
    """

    def __init__(
        self,
        download_directory: Path = Path("downloads"),
        temp_directory: Path = Path("temp"),
    ) -> None:

        self.download_directory = download_directory
        self.temp_directory = temp_directory

        self.downloader = Downloader(
            self.download_directory
        )

        self.audio_extractor = AudioExtractor()

        self.transcriber = Transcriber()

        self.chunker = Chunker()

        self.embedder = Embedder()

        self.index = VectorIndex()

    def process_video(
        self,
        video_file: Path,
    ) -> None:
        """
        Run the complete preprocessing pipeline for a local video.
        """

        print()
        print("=" * 60)
        print("Starting Forge pipeline...")
        print("=" * 60)

        audio = self.audio_extractor.extract(
            video_file,
            self.temp_directory,
        )

        transcript = self.transcriber.transcribe(
            audio,
        )

        chunks = self.chunker.chunk(
            transcript,
        )

        embeddings = self.embedder.generate(
            chunks,
        )

        self.index.build(
            embeddings,
        )

        print()
        print("=" * 60)
        print("Pipeline completed successfully.")
        print("=" * 60)

    def search(
        self,
        query: str,
        top_k: int = 5,
    ):
        """
        Search the indexed transcript.
        """

        return self.index.search(
            query,
            top_k,
        )