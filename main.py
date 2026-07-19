"""
Entry point for Forge of the Walrus.
"""

from __future__ import annotations

from app.core.application import ForgeApplication


def main() -> None:
    """
    Launch the application.
    """

    application = ForgeApplication()

    application.run()


if __name__ == "__main__":
    main()