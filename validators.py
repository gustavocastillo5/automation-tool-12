import re
from typing import Union, Optional

def validate_coordinate(value: Union[int, float]) -> bool:
    """
    Checks if a coordinate value is within standard screen bounds.

    Args:
        value: The X or Y coordinate to validate.

    Returns:
        bool: True if coordinate is within 0-10000 range.
    """
    return 0 <= value <= 10000

def validate_interval(interval: float) -> bool:
    """
    Ensures click interval is not negative or zero to prevent CPU spikes.

    Args:
        interval: The delay in seconds between clicks.

    Returns:
        bool: True if interval is greater than 0.001.
    """
    return isinstance(interval, (int, float)) and interval >= 0.001

def validate_hotkey(key: str) -> bool:
    """
    Verifies hotkey format against basic keyboard character patterns.

    Args:
        key: The key identifier to validate.

    Returns:
        bool: True if key is a single character or valid function key.
    """
    pattern = r'^[a-z0-9]|f([1-9]|1[0-2])$'
    return bool(re.match(pattern, key.lower()))

def sanitize_input(user_input: Optional[str]) -> str:
    """
    Strips whitespace and converts input to lowercase for safe processing.

    Args:
        user_input: The raw string from user interface.

    Returns:
        str: The sanitized lowercase input string.
    """
    if user_input is None:
        return ""
    return user_input.strip().lower()