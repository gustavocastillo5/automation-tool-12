import re
from typing import Union, Tuple

def validate_interval(interval: Union[int, float]) -> bool:
    """
    Validates that the click interval is a non-negative number.

    :param interval: The time delay in seconds between clicks.
    :return: True if the interval is valid, False otherwise.
    """
    return isinstance(interval, (int, float)) and interval >= 0

def validate_coordinates(x: int, y: int) -> bool:
    """
    Checks if coordinates are non-negative integers.

    :param x: Horizontal screen position.
    :param y: Vertical screen position.
    :return: True if coordinates are valid screen pixels.
    """
    return all(isinstance(val, int) and val >= 0 for val in (x, y))

def validate_hotkey_string(hotkey: str) -> bool:
    """
    Verifies that the hotkey string matches standard keyboard input patterns.

    :param hotkey: The keyboard shortcut to trigger the autoclicker.
    :return: True if format is valid, False otherwise.
    """
    pattern = r"^[a-zA-Z0-9\+\-_]+$"
    return bool(re.match(pattern, hotkey))

def validate_click_count(count: int) -> bool:
    """
    Ensures the click count is either positive or zero (infinite).

    :param count: Total number of clicks to perform.
    :return: True if the count is valid.
    """
    return isinstance(count, int) and count >= 0