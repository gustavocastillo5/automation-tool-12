import json
import os
from typing import Dict, Any

DEFAULT_CONFIG = {
    "interval": 0.1,
    "button": "left",
    "repeat_mode": "toggle",
    "max_clicks": 0,
    "hotkey": "f6"
}

CONFIG_FILE = "settings.json"

def load_config() -> Dict[str, Any]:
    """Load configuration from file or return defaults."""
    if not os.path.exists(CONFIG_FILE):
        save_config(DEFAULT_CONFIG)
        return DEFAULT_CONFIG

    try:
        with open(CONFIG_FILE, "r") as f:
            user_config = json.load(f)
            # Merge with defaults to ensure all keys exist
            return {**DEFAULT_CONFIG, **user_config}
    except (json.JSONDecodeError, IOError):
        return DEFAULT_CONFIG

def save_config(config: Dict[str, Any]) -> None:
    """Persist configuration to local file."""
    with open(CONFIG_FILE, "w") as f:
        json.dump(config, f, indent=4)

# Active configuration instance
settings = load_config()