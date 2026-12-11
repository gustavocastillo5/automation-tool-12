import json
import os

def load_click_sequence(filepath):
    """Loads click coordinates and intervals from JSON file."""
    if not os.path.exists(filepath):
        return []
    
    try:
        with open(filepath, 'r') as f:
            data = json.load(f)
            return data if isinstance(data, list) else []
    except (json.JSONDecodeError, IOError):
        return []

def save_click_sequence(filepath, sequence):
    """Persists click sequence data to target JSON file."""
    try:
        with open(filepath, 'w') as f:
            json.dump(sequence, f, indent=4)
        return True
    except IOError:
        return False

def validate_sequence(sequence):
    """Verifies structure of coordinate objects."""
    required_keys = {'x', 'y', 'interval'}
    for step in sequence:
        if not all(key in step for key in required_keys):
            return False
        if not all(isinstance(step[k], (int, float)) for k in required_keys):
            return False
    return True