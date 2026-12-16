import json
import os
from datetime import datetime
from typing import Dict, Any

LOG_FILE = "click_history.json"

def save_click_data(data: Dict[str, Any]) -> None:
    """Appends click event data to local json storage."""
    entry = {
        "timestamp": datetime.now().isoformat(),
        "coords": data.get("coords", (0, 0)),
        "interval": data.get("interval", 0.0),
        "button": data.get("button", "left")
    }

    history = []
    if os.path.exists(LOG_FILE):
        with open(LOG_FILE, "r") as f:
            try:
                history = json.load(f)
            except json.JSONDecodeError:
                history = []

    history.append(entry)

    with open(LOG_FILE, "w") as f:
        json.dump(history, f, indent=4)

def get_last_session() -> list:
    """Retrieves historical click data from storage."""
    if not os.path.exists(LOG_FILE):
        return []
    
    with open(LOG_FILE, "r") as f:
        try:
            return json.load(f)
        except (json.JSONDecodeError, IOError):
            return []