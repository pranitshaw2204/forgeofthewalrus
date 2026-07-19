"""
YouTube downloader for Forge of the Walrus.

Downloads a YouTube video and stores a metadata file beside it.
"""

from __future__ import annotations

import json
from pathlib import Path

import yt_dlp


class Downloader:
    """
    Downloads YouTube videos and writes metadata beside the
    downloaded file.
    """

    def __init__(self, download_directory: Path) -> None:
        self.download_directory = download_directory
        self.download_directory.mkdir(parents=True, exist_ok=True)

    def download(self, url: str) -> Path:
        """
        Download a YouTube video.

        Args:
            url:
                Public YouTube URL.

        Returns:
            Path to the downloaded video.

        Raises:
            RuntimeError:
                If the download fails.
        """

        output_template = str(
            self.download_directory / "%(title)s [%(id)s].%(ext)s"
        )

        options = self._build_options(output_template)

        try:
            with yt_dlp.YoutubeDL(options) as ydl:

                info = ydl.extract_info(
                    url,
                    download=True,
                )

                filename = Path(
                    ydl.prepare_filename(info)
                )

                self._write_metadata(
                    filename,
                    info,
                )

                return filename

        except Exception as error:
            raise RuntimeError(
                f"Failed to download video: {error}"
            ) from error

    def _build_options(self, output_template: str) -> dict:
        """
        Build yt-dlp options.
        """

        options = {
            "outtmpl": output_template,
            "noplaylist": True,
            "quiet": False,
        }

        cookies_file = Path("config") / "cookies.txt"

        if (
            cookies_file.exists()
            and cookies_file.stat().st_size > 0
        ):
            options["cookiefile"] = str(cookies_file)

        return options

    def _write_metadata(
        self,
        video_file: Path,
        info: dict,
    ) -> None:
        """
        Write metadata beside the downloaded video.
        """

        metadata = {
            "id": info.get("id"),
            "title": info.get("title"),
            "uploader": info.get("uploader"),
            "channel_id": info.get("channel_id"),
            "duration": info.get("duration"),
            "upload_date": info.get("upload_date"),
            "description": info.get("description"),
            "thumbnail": info.get("thumbnail"),
            "webpage_url": info.get("webpage_url"),
        }

        metadata_file = video_file.with_suffix(
            ".metadata.json"
        )

        with metadata_file.open(
            "w",
            encoding="utf-8",
        ) as file:

            json.dump(
                metadata,
                file,
                indent=4,
                ensure_ascii=False,
            )