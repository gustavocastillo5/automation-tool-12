import json
import os
from typing import Dict, Any

# Default settings for the autoclicker
DEFAULT_CONFIG = {
    "interval": 0.1,
    "button": "left",
    "repeat": 0,
    "hotkey": "f6"
}

CONFIG_FILE = "config.json"

def load_config() -> Dict[str, Any]:
    """Loads configuration from JSON file or returns defaults."""
    if not os.path.exists(CONFIG_FILE):
        save_config(DEFAULT_CONFIG)
        return DEFAULT_CONFIG
    
    try:
        with open(CONFIG_FILE, "r") as f:
            user_config = json.load(f)
            # Merge user config with defaults to ensure all keys exist
            return {**DEFAULT_CONFIG, **user_config}
    except (json.JSONDecodeError, IOError):
        return DEFAULT_CONFIG

def save_config(config: Dict[str, Any]) -> None:
    """Persists configuration to the local JSON file."""
    try:
        with open(CONFIG_FILE, "w") as f:
            json.dump(config, f, indent=4)
    except IOError as e:
        print(f"Configuration save failed: {e}")