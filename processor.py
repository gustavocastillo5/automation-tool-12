import json
import os
from typing import Dict, Any, Optional

def load_click_config(filepath: str) -> Dict[str, Any]:
    """Loads autoclicker parameters from JSON file."""
    default_config = {"interval": 0.1, "button": "left", "clicks": 1}
    
    if not os.path.exists(filepath):
        return default_config
    
    try:
        with open(filepath, 'r') as f:
            return {**default_config, **json.load(f)}
    except (json.JSONDecodeError, IOError):
        return default_config

def save_click_config(filepath: str, data: Dict[str, Any]) -> bool:
    """Persists current clicker settings to disk."""
    try:
        with open(filepath, 'w') as f:
            json.dump(data, f, indent=4)
        return True
    except IOError:
        return False

def validate_coordinates(coords: Any) -> bool:
    """Checks if coordinates are valid integer pairs."""
    if not isinstance(coords, (list, tuple)) or len(coords) != 2:
        return False
    return all(isinstance(i, int) for i in coords)

def format_click_event(action: str, pos: tuple) -> str:
    """Creates string representation for logging."""
    return f"Action: {action} at position {pos}"