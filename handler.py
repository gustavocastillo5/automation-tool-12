import json
import os
from typing import Dict, Any

CONFIG_PATH = "autoclicker_data.json"

def save_click_profile(profile_name: str, settings: Dict[str, Any]) -> None:
    """Saves clicker parameters to a local json file."""
    data = load_all_profiles()
    data[profile_name] = settings
    
    with open(CONFIG_PATH, "w") as f:
        json.dump(data, f, indent=4)

def load_all_profiles() -> Dict[str, Any]:
    """Retrieves all stored profiles from disk."""
    if not os.path.exists(CONFIG_PATH):
        return {}
    
    try:
        with open(CONFIG_PATH, "r") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return {}

def get_profile(profile_name: str) -> Dict[str, Any]:
    """Fetches specific profile settings by name."""
    profiles = load_all_profiles()
    return profiles.get(profile_name, {})

def validate_settings(settings: Dict[str, Any]) -> bool:
    """Verifies required keys exist in settings."""
    required = {"interval", "button", "repeat_count"}
    return all(key in settings for key in required)