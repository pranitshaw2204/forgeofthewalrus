"""
Main application class for Forge of the Walrus.
"""

from __future__ import annotations

import logging

from app.core.startup import StartupManager


class ForgeApplication:
    """
    Main application object.

    Responsible for coordinating the startup and lifetime
    of Forge of the Walrus.
    """

    def __init__(self) -> None:

        self.logger: logging.Logger | None = None

    def run(self) -> None:
        """
        Start the application.
        """

        startup_manager = StartupManager()

        self.logger = startup_manager.initialize()

        self.logger.info("Forge of the Walrus is now running.")

        print("Forge of the Walrus started successfully.")