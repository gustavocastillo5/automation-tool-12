import json
import os
from typing import Dict, Any

CONFIG_FILE = "settings.json"

DEFAULT_SETTINGS = {
    "interval": 0.1,
    "button": "left",
    "hotkey": "f6",
    "repeat": 0
}

def load_config() -> Dict[str, Any]:
    """Load configuration from JSON file or return defaults."""
    if not os.path.exists(CONFIG_FILE):
        return DEFAULT_SETTINGS
    
    try:
        with open(CONFIG_FILE, "r") as f:
            return {**DEFAULT_SETTINGS, **json.load(f)}
    except (json.JSONDecodeError, IOError):
        return DEFAULT_SETTINGS

def save_config(settings: Dict[str, Any]) -> None:
    """Persist configuration to JSON file."""
    try:
        with open(CONFIG_FILE, "w") as f:
            json.dump(settings, f, indent=4)
    except IOError as e:
        print(f"Configuration save failure: {e}")

if __name__ == "__main__":
    # Initialize configuration file if missing
    if not os.path.exists(CONFIG_FILE):
        save_config(DEFAULT_SETTINGS)