"""
Logging configuration for Forge of the Walrus.

This module creates and configures the application's logger.
All modules should obtain their logger from here instead of
creating their own logging configuration.
"""

from __future__ import annotations

import logging
from pathlib import Path


LOGGER_NAME = "ForgeOfTheWalrus"


def setup_logger(log_directory: Path) -> logging.Logger:
    """
    Configure and return the application's logger.

    Args:
        log_directory:
            Directory where log files will be stored.

    Returns:
        Configured logger instance.
    """

    log_directory.mkdir(parents=True, exist_ok=True)

    log_file = log_directory / "forge.log"

    logger = logging.getLogger(LOGGER_NAME)

    if logger.handlers:
        return logger

    logger.setLevel(logging.INFO)

    formatter = logging.Formatter(
        fmt="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    file_handler = logging.FileHandler(log_file, encoding="utf-8")
    file_handler.setFormatter(formatter)

    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    logger.propagate = False

    logger.info("Logger initialized.")

    return logger