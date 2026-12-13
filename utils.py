import time
import random
from typing import Tuple, Optional

def calculate_jitter(base_delay: float, jitter_percentage: float = 0.1) -> float:
    """
    Calculate randomized delay time to mimic human clicking behavior.

    Args:
        base_delay: The standard delay in seconds.
        jitter_percentage: The maximum percentage variation.

    Returns:
        A randomized delay float value.
    """
    jitter_range = base_delay * jitter_percentage
    actual_delay = base_delay + random.uniform(-jitter_range, jitter_range)
    return max(0.01, actual_delay)

def human_sleep(duration: float) -> None:
    """
    Sleep for a duration modified by a slight randomized jitter.

    Args:
        duration: Target sleep time in seconds.
    """
    actual_time = calculate_jitter(duration, 0.15)
    time.sleep(actual_time)

def validate_coordinates(x: int, y: int, screen_size: Tuple[int, int]) -> bool:
    """
    Verify that click coordinates fall within display boundaries.

    Args:
        x: Horizontal coordinate.
        y: Vertical coordinate.
        screen_size: A tuple containing (width, height) of the screen.

    Returns:
        True if coordinates are valid, False otherwise.
    """
    max_x, max_y = screen_size
    return 0 <= x <= max_x and 0 <= y <= max_y

def format_elapsed_time(seconds: float) -> str:
    """
    Format elapsed seconds into a readable string format.

    Args:
        seconds: Total elapsed time in seconds.

    Returns:
        Formatted string in HH:MM:SS format.
    """
    mins, secs = divmod(int(seconds), 60)
    hours, mins = divmod(mins, 60)
    return f"{hours:02d}:{mins:02d}:{secs:02d}"
