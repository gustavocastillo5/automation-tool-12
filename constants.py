import os

# Application configuration constants
APP_NAME = "automation-tool-12"
DEFAULT_CLICK_INTERVAL = 0.1
MAX_CLICK_LIMIT = 1000000

# UI and Display constants
WINDOW_TITLE = "AutoClicker Pro"
DEFAULT_RESOLUTION = (800, 600)

# System paths
LOG_FILE_PATH = os.path.join(os.getcwd(), "logs", "activity.log")
CONFIG_FILE_PATH = "config.json"

# Input emulation constants
MOUSE_LEFT = "left"
MOUSE_RIGHT = "right"
MOUSE_MIDDLE = "middle"

# Status codes for internal messaging
STATUS_IDLE = 0
STATUS_RUNNING = 1
STATUS_STOPPED = 2
STATUS_ERROR = -1

# Default keyboard shortcuts
TOGGLE_HOTKEY = "f6"
EXIT_HOTKEY = "f9"