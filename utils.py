import time
import pyautogui
from typing import Tuple, Optional

def get_mouse_position() -> Tuple[int, int]:
    """Retrieve current X and Y coordinates of the mouse.

    Returns:
        Tuple[int, int]: The current (x, y) screen coordinates.
    """
    return pyautogui.position()

def safe_click(x: int, y: int, interval: float = 0.1) -> None:
    """Perform a click at the specified coordinates safely.

    Args:
        x (int): Horizontal screen position.
        y (int): Vertical screen position.
        interval (float): Delay in seconds before the click.
    """
    time.sleep(interval)
    pyautogui.click(x, y)

def validate_coordinates(x: int, y: int, screen_size: Optional[Tuple[int, int]] = None) -> bool:
    """Check if provided coordinates are within screen bounds.

    Args:
        x (int): Horizontal position to validate.
        y (int): Vertical position to validate.
        screen_size (Optional[Tuple[int, int]]): Optional custom screen dimensions.

    Returns:
        bool: True if coordinates are inside screen bounds.
    """
    w, h = screen_size or pyautogui.size()
    return 0 <= x < w and 0 <= y < h

def perform_macro_sequence(coordinates: list[Tuple[int, int]], delay: float = 0.5) -> None:
    """Execute a series of clicks based on a list of positions.

    Args:
        coordinates (list[Tuple[int, int]]): Sequence of (x, y) targets.
        delay (float): Time in seconds between actions.
    """
    for x, y in coordinates:
        safe_click(x, y, delay)