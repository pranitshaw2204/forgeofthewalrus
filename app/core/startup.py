"""
Startup routines for Forge of the Walrus.

The StartupManager prepares the application before it begins
running. It is responsible for creating required directories
and initializing core services.
"""

from __future__ import annotations

import logging

from app.core.constants import (
    CACHE_DIR,
    EXPORT_DIR,
    LOGS_DIR,
    MODELS_DIR,
    TEMP_DIR,
)

from app.core.logger import setup_logger
from app.utils.filesystem import ensure_directories


class StartupManager:
    """
    Handles application startup.
    """

    def __init__(self) -> None:

        self.logger: logging.Logger | None = None

    def initialize(self) -> logging.Logger:
        """
        Initialize the application.

        Returns:
            Configured application logger.
        """

        ensure_directories(
            [
                CACHE_DIR,
                EXPORT_DIR,
                LOGS_DIR,
                MODELS_DIR,
                TEMP_DIR,
            ]
        )

        self.logger = setup_logger(LOGS_DIR)

        self.logger.info("Startup completed successfully.")

        return self.logger