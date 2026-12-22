import re
from typing import Dict, Any, Optional

def validate_click_config(config: Dict[str, Any]) -> bool:
    """
    Validates configuration schema for autoclicker settings.
    Ensures interval, clicks, and coordinate values are within bounds.
    """
    required_keys = {'interval', 'clicks', 'x', 'y'}
    if not all(key in config for key in required_keys):
        return False

    # Validate numeric types and ranges
    try:
        if not (0.01 <= float(config['interval']) <= 60.0):
            return False
        if not (isinstance(config['clicks'], int) and config['clicks'] >= -1):
            return False
        if not (isinstance(config['x'], int) and isinstance(config['y'], int)):
            return False
    except (ValueError, TypeError):
        return False

    return True

def sanitize_macro_name(name: str) -> str:
    """
    Cleans user-provided strings for macro storage.
    Removes special characters to prevent path traversal issues.
    """
    return re.sub(r'[^a-zA-Z0-9_-]', '', name).strip()

def get_valid_int(value: Any, default: int = 0) -> int:
    """
    Safely casts values to integer with fallback.
    """
    try:
        return int(value)
    except (ValueError, TypeError):
        return default