from typing import Final

# Timing parameters for clicking operations
MIN_INTERVAL: Final[float] = 0.01
MAX_INTERVAL: Final[float] = 5.0
DEFAULT_INTERVAL: Final[float] = 0.1

# Coordinates and screen bounds
SCREEN_WIDTH: Final[int] = 1920
SCREEN_HEIGHT: Final[int] = 1080

# Default application settings
DEFAULT_BUTTON: Final[str] = "left"
MAX_CLICKS: Final[int] = 99999

# System specific exit keys
EXIT_KEY: Final[str] = "f6"
START_KEY: Final[str] = "f7"

# UI configurations
WINDOW_TITLE: Final[str] = "automation-tool-12"
VERSION: Final[str] = "1.0.4"

def get_app_metadata() -> dict[str, str]:
    """Return application identification metadata."""
    return {
        "title": WINDOW_TITLE,
        "version": VERSION
    }