import json
import os
from typing import Dict, Any, Optional

# Configuration paths and default structures
CONFIG_PATH = "settings.json"

def load_click_profile(profile_name: str) -> Dict[str, Any]:
    """Reads click coordinates and intervals from json file."""
    if not os.path.exists(CONFIG_PATH):
        return {"interval": 0.1, "points": []}
    
    with open(CONFIG_PATH, 'r') as f:
        data = json.load(f)
        return data.get(profile_name, {})

def save_click_profile(profile_name: str, config: Dict[str, Any]) -> bool:
    """Persists current click settings to disk."""
    try:
        full_data = {}
        if os.path.exists(CONFIG_PATH):
            with open(CONFIG_PATH, 'r') as f:
                full_data = json.load(f)
        
        full_data[profile_name] = config
        
        with open(CONFIG_PATH, 'w') as f:
            json.dump(full_data, f, indent=4)
        return True
    except (IOError, TypeError):
        return False

def validate_coordinates(points: list) -> bool:
    """Ensures point list follows x, y format."""
    for p in points:
        if not isinstance(p, dict) or 'x' not in p or 'y' not in p:
            return False
    return True