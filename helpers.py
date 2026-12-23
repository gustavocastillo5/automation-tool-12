import time
from typing import Tuple, Optional

def get_coordinates(x: int, y: int) -> Tuple[int, int]:
    """Validate and return screen coordinates as a tuple.

    Args:
        x: The horizontal coordinate.
        y: The vertical coordinate.

    Returns:
        A tuple containing validated x and y coordinates.
    """
    return max(0, x), max(0, y)

def format_delay(seconds: float) -> str:
    """Convert seconds into a readable string format for logs.

    Args:
        seconds: Duration in seconds.

    Returns:
        Formatted string representation of time.
    """
    return f"{seconds:.3f}s"

def throttle_execution(interval: float) -> None:
    """Pause execution to maintain click rate stability.

    Args:
        interval: Seconds to sleep between operations.
    """
    if interval > 0:
        time.sleep(interval)

def validate_click_count(count: int) -> int:
    """Ensure the click count is a positive integer.

    Args:
        count: Number of clicks requested.

    Returns:
        Validated integer count.
    """
    return max(1, count)