import sys

# Application configuration constants
APP_NAME = "automation-tool-12"
VERSION = "1.0.0"

# Timing intervals in seconds
DEFAULT_DELAY = 0.5
MIN_INTERVAL = 0.01
MAX_INTERVAL = 60.0

# Mouse action types
CLICK_LEFT = "left"
CLICK_RIGHT = "right"
CLICK_DOUBLE = "double"

# OS-specific settings
IS_WINDOWS = sys.platform == "win32"
IS_MACOS = sys.platform == "darwin"

# Keyboard hotkeys
STOP_HOTKEY = "f9"
START_HOTKEY = "f8"

# Precision settings
COORD_PRECISION = 2
RETRY_ATTEMPTS = 3

def get_app_header():
    """Returns formatted string for console logs."""
    return f"[{APP_NAME} v{VERSION}]"