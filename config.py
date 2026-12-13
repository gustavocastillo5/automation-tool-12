import json
import os
from typing import Dict, Any

# Default settings for the autoclicker
DEFAULT_CONFIG = {
    "interval": 0.1,
    "button": "left",
    "max_clicks": 1000,
    "random_delay": True
}

def load_config(file_path: str = "config.json") -> Dict[str, Any]:
    """Load configuration from JSON or return defaults."""
    if not os.path.exists(file_path):
        return DEFAULT_CONFIG

    try:
        with open(file_path, "r") as f:
            user_config = json.load(f)
            # Merge defaults with user settings
            return {**DEFAULT_CONFIG, **user_config}
    except (json.JSONDecodeError, IOError):
        return DEFAULT_CONFIG

def save_config(config: Dict[str, Any], file_path: str = "config.json") -> None:
    """Persist current configuration to disk."""
    try:
        with open(file_path, "w") as f:
            json.dump(config, f, indent=4)
    except IOError:
        pass
