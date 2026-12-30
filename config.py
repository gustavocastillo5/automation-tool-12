import os
from typing import Dict, Any

class AppConfig:
    """Central configuration management for the autoclicker."""
    
    def __init__(self):
        self.settings: Dict[str, Any] = {
            "click_interval": 0.1,
            "button": "left",
            "random_delay_enabled": True,
            "max_attempts": 1000,
            "log_file": "automation.log"
        }

    def update_setting(self, key: str, value: Any) -> None:
        """Updates a specific configuration key if it exists."""
        if key in self.settings:
            self.settings[key] = value
        else:
            raise ValueError(f"Invalid setting key: {key}")

    @property
    def interval(self) -> float:
        return float(self.settings.get("click_interval", 0.1))

    def load_environment_overrides(self) -> None:
        """Overrides defaults using environment variables if present."""
        env_val = os.getenv("CLICK_INTERVAL")
        if env_val:
            self.settings["click_interval"] = float(env_val)

# Instantiate singleton for global access
config = AppConfig()
config.load_environment_overrides()