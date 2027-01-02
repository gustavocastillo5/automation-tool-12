import time
import logging
from typing import Tuple, Optional

logger = logging.getLogger(__name__)

def calculate_sleep_interval(base_interval: float, jitter: float = 0.1) -> float:
    """
    Calculate a randomized sleep interval to avoid detection.

    Args:
        base_interval: The target delay in seconds.
        jitter: Maximum fluctuation percentage.

    Returns:
        A randomized sleep duration in seconds.
    """
    import random
    variation = base_interval * jitter
    return max(0.01, base_interval + random.uniform(-variation, variation))

def format_coordinates(x: int, y: int) -> Tuple[int, int]:
    """
    Validate and sanitize mouse coordinate inputs.

    Args:
        x: Horizontal coordinate.
        y: Vertical coordinate.

    Returns:
        A tuple of validated coordinate integers.
    """
    return (max(0, x), max(0, y))

def get_timestamp() -> str:
    """
    Generate a current UTC formatted timestamp string.

    Returns:
        ISO format timestamp string.
    """
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())

def validate_click_count(count: Optional[int]) -> int:
    """
    Ensure click count is a positive integer.

    Args:
        count: User requested click count.

    Returns:
        Validated positive integer.
    """
    if count is None or count <= 0:
        return 1
    return count