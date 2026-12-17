import json
import os
from datetime import datetime
from typing import Any, Dict

LOG_FILE = 'click_history.json'

def save_click_event(action: str, coordinates: tuple) -> None:
    """Appends a click event to the JSON log file."""
    entry = {
        "timestamp": datetime.now().isoformat(),
        "action": action,
        "x": coordinates[0],
        "y": coordinates[1]
    }

    history = load_history()
    history.append(entry)

    try:
        with open(LOG_FILE, 'w') as f:
            json.dump(history, f, indent=4)
    except IOError as e:
        print(f"Critical: Failed to write to log file: {e}")

def load_history() -> list:
    """Reads existing log data from the local storage."""
    if not os.path.exists(LOG_FILE):
        return []
    
    try:
        with open(LOG_FILE, 'r') as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return []

def clear_logs() -> None:
    """Removes the click history log file entirely."""
    if os.path.exists(LOG_FILE):
        os.remove(LOG_FILE)