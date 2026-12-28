import json
from typing import Dict, Any, Optional
from pathlib import Path

class ConfigManager:
    """Handles loading and saving of autoclicker configuration parameters."""

    def __init__(self, filepath: str = "config.json") -> None:
        self.filepath: Path = Path(filepath)
        self.settings: Dict[str, Any] = {"interval": 0.1, "button": "left", "repeat": -1}

    def load(self) -> Dict[str, Any]:
        """Reads configuration from local JSON file if it exists."""
        if self.filepath.exists():
            with open(self.filepath, "r") as f:
                self.settings.update(json.load(f))
        return self.settings

    def save(self, new_settings: Dict[str, Any]) -> None:
        """Updates settings and persists to the filesystem."""
        self.settings.update(new_settings)
        with open(self.filepath, "w") as f:
            json.dump(self.settings, f, indent=4)

    def get(self, key: str, default: Optional[Any] = None) -> Any:
        """Retrieves a specific configuration value safely."""
        return self.settings.get(key, default)