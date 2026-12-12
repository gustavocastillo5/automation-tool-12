import json
import os

DEFAULT_CONFIG = {
    "click_interval_ms": 100,
    "click_button": "left",
    "hold_modifier": None,
    "safety_stop_key": "esc",
    "randomization_ms": 10,
}


def load_configuration(filepath: str = "config.json") -> dict:
    """Load configuration from disk, falling back to defaults if missing."""
    config = DEFAULT_CONFIG.copy()
    
    if os.path.exists(filepath):
        try:
            with open(filepath, "r", encoding="utf-8") as f:
                user_config = json.load(f)
                if isinstance(user_config, dict):
                    config.update(user_config)
        except (json.JSONDecodeError, IOError):
            pass
            
    return config


def save_configuration(config: dict, filepath: str = "config.json") -> None:
    """Save current configuration dictionary to disk."""
    try:
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(config, f, indent=4)
    except IOError:
        pass
