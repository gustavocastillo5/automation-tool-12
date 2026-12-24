import json
import os

# default configuration settings for the autoclicker
DEFAULT_CONFIG = {
    "interval": 0.1,
    "button": "left",
    "repeat": True,
    "hotkey": "f8"
}

CONFIG_FILE = "settings.json"

def load_config():
    """loads configuration from json file or returns defaults"""
    if not os.path.exists(CONFIG_FILE):
        return DEFAULT_CONFIG

    try:
        with open(CONFIG_FILE, "r") as f:
            user_config = json.load(f)
            # merge user settings with defaults to handle missing keys
            return {**DEFAULT_CONFIG, **user_config}
    except (json.JSONDecodeError, IOError):
        return DEFAULT_CONFIG

def save_config(config_data):
    """persists current configuration to json file"""
    try:
        with open(CONFIG_FILE, "w") as f:
            json.dump(config_data, f, indent=4)
    except IOError as e:
        print(f"failed to save configuration: {e}")