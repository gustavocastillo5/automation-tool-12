from typing import Dict, Any, Optional
import json
import os

class ConfigManager:
    """Handles loading and saving of autoclicker configuration settings."""

    def __init__(self, filepath: str = "settings.json") -> None:
        self.filepath: str = filepath
        self.defaults: Dict[str, Any] = {
            "interval": 0.1,
            "button": "left",
            "hotkey": "f8"
        }

    def load_config(self) -> Dict[str, Any]:
        """Reads configuration from disk or returns defaults."""
        if not os.path.exists(self.filepath):
            return self.defaults
        
        try:
            with open(self.filepath, "r") as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError):
            return self.defaults

    def save_config(self, data: Dict[str, Any]) -> bool:
        """Persists current configuration to a JSON file."""
        try:
            with open(self.filepath, "w") as f:
                json.dump(data, f, indent=4)
            return True
        except IOError:
            return False

    def get_setting(self, key: str, default: Optional[Any] = None) -> Any:
        """Retrieves a single setting value with fallback."""
        config: Dict[str, Any] = self.load_config()
        return config.get(key, default or self.defaults.get(key))