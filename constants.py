import json
import os
from typing import Dict, Any

# Default click configuration values
DEFAULT_CONFIG = {
    "interval": 0.1,
    "button": "left",
    "repeat": -1,
    "random_jitter": 0.05
}

# Path constants for file operations
CONFIG_FILE = "autoclicker_data.json"

def load_settings(filepath: str = CONFIG_FILE) -> Dict[str, Any]:
    """
    Loads configuration data from a JSON file.
    Returns default settings if file is missing.
    """
    if not os.path.exists(filepath):
        return DEFAULT_CONFIG
    
    try:
        with open(filepath, "r") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return DEFAULT_CONFIG

def save_settings(data: Dict[str, Any], filepath: str = CONFIG_FILE) -> bool:
    """
    Persists configuration data to a JSON file.
    """
    try:
        with open(filepath, "w") as f:
            json.dump(data, f, indent=4)
        return True
    except IOError:
        return False

# Exported configuration constants
SUPPORTED_BUTTONS = ["left", "right", "middle"]
MAX_INTERVAL = 60.0