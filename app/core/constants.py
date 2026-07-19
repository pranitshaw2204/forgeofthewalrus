"""
Global constants for Forge of the Walrus.

This module defines important project paths and application-wide constants.
"""

from __future__ import annotations

from pathlib import Path

# ---------------------------------------------------------------------------
# Project Information
# ---------------------------------------------------------------------------

APPLICATION_NAME = "Forge of the Walrus"
APPLICATION_VERSION = "0.1.0"

# ---------------------------------------------------------------------------
# Project Paths
# ---------------------------------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[2]

APP_DIR = PROJECT_ROOT / "app"

CONFIG_DIR = PROJECT_ROOT / "config"

ASSETS_DIR = PROJECT_ROOT / "assets"

CACHE_DIR = PROJECT_ROOT / "cache"

EXPORT_DIR = PROJECT_ROOT / "exports"

MODELS_DIR = PROJECT_ROOT / "models"

TEMP_DIR = PROJECT_ROOT / "temp"

LOGS_DIR = PROJECT_ROOT / "logs"

DOCS_DIR = PROJECT_ROOT / "docs"

TESTS_DIR = PROJECT_ROOT / "tests"

# ---------------------------------------------------------------------------
# Logging
# ---------------------------------------------------------------------------

LOG_FILE_NAME = "forge.log"