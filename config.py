import json
import os
from typing import Dict, Any

DEFAULT_CONFIG: Dict[str, Any] = {
    "click_interval_ms": 100,
    "click_button": "left",
    "hold_delay_ms": 10,
    "toggle_key": "f6",
    "safety_stop_enabled": True,
    "max_clicks_per_second": 50
}

class ConfigLoader:
    def __init__(self, config_path: str = "config.json") -> None:
        self.config_path = config_path

    def load(self) -> Dict[str, Any]:
        config = DEFAULT_CONFIG.copy()
        
        if os.path.exists(self.config_path):
            try:
                with open(self.config_path, "r", encoding="utf-8") as f:
                    user_config = json.load(f)
                    if isinstance(user_config, dict):
                        config.update(user_config)
            except (json.JSONDecodeError, IOError):
                pass
                
        return config

    def save(self, config: Dict[str, Any]) -> None:
        try:
            with open(self.config_path, "w", encoding="utf-8") as f:
                json.dump(config, f, indent=4)
        except IOError:
            pass
