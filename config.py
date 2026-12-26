import json
import os

CONFIG_FILE = "autoclicker_config.json"

DEFAULT_CONFIG = {
    "cps": 10,
    "hotkey": "F6",
    "click_type": "left",
    "toggle_mode": True,
    "sound_enabled": False
}

def load_config():
    """Load configuration from disk or return defaults."""
    if not os.path.exists(CONFIG_FILE):
        save_config(DEFAULT_CONFIG)
        return DEFAULT_CONFIG.copy()
    
    try:
        with open(CONFIG_FILE, "r") as f:
            data = json.load(f)
            # Merge with defaults to ensure all keys exist
            config = DEFAULT_CONFIG.copy()
            config.update(data)
            return config
    except (json.JSONDecodeError, IOError):
        return DEFAULT_CONFIG.copy()

def save_config(config_data):
    """Save current configuration dictionary to disk."""
    try:
        with open(CONFIG_FILE, "w") as f:
            json.dump(config_data, f, indent=4)
    except IOError as e:
        print(f"Failed to save configuration: {e}")

class AppConfig:
    """Singleton-like configuration manager for the autoclicker."""
    def __init__(self):
        self._data = load_config()

    def get(self, key):
        return self._data.get(key)

    def set(self, key, value):
        self._data[key] = value
        save_config(self._data)
