import json
import os

class ClickConfigProcessor:
    """Handles loading and saving of autoclicker configuration profiles."""

    def __init__(self, filepath="click_config.json"):
        self.filepath = filepath

    def load_config(self):
        """Load configuration from disk, returning defaults if file missing."""
        if not os.path.exists(self.filepath):
            return self._default_config()
        
        try:
            with open(self.filepath, "r") as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError):
            return self._default_config()

    def save_config(self, config_data):
        """Save current configuration dictionary to disk securely."""
        try:
            with open(self.filepath, "w") as f:
                json.dump(config_data, f, indent=4)
            return True
        except IOError:
            return False

    def _default_config(self):
        """Provide default clicker parameters."""
        return {
            "cps": 10,
            "button": "left",
            "toggle_key": "f6",
            "randomization_ms": 15
        }

    def validate_config(self, config_data):
        """Ensure configuration values fall within safe operational limits."""
        if not isinstance(config_data, dict):
            return False
        
        cps = config_data.get("cps", 0)
        if not (1 <= cps <= 100):
            return False
            
        button = config_data.get("button")
        if button not in ["left", "right", "middle"]:
            return False
            
        return True
