import json
import os
from typing import Dict, Any

CONFIG_PATH = "autoclicker_data.json"

def load_click_settings() -> Dict[str, Any]:
    """Load autoclicker configuration from local storage."""
    if not os.path.exists(CONFIG_PATH):
        return {"interval": 0.1, "button": "left", "repeat": 0}
    
    try:
        with open(CONFIG_PATH, "r") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return {}

def save_click_settings(data: Dict[str, Any]) -> bool:
    """Persist autoclicker configuration to local storage."""
    try:
        with open(CONFIG_PATH, "w") as f:
            json.dump(data, f, indent=4)
        return True
    except IOError:
        return False

def validate_settings(settings: Dict[str, Any]) -> bool:
    """Validate structure and types of settings dict."""
    required_keys = {"interval", "button", "repeat"}
    if not required_keys.issubset(settings.keys()):
        return False
    return isinstance(settings["interval"], float) and settings["interval"] > 0