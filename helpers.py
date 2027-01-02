import time
import random
from typing import Tuple

def calculate_jitter(base_delay: float, jitter_range: float = 0.05) -> float:
    """Calculate randomized delay to mimic human behavior in autoclicker."""
    jitter = random.uniform(-jitter_range, jitter_range)
    actual_delay = base_delay + jitter
    return max(0.01, actual_delay)

def human_sleep(base_delay: float) -> None:
    """Sleep for a randomized duration based on base delay."""
    delay = calculate_jitter(base_delay)
    time.sleep(delay)

def validate_coordinates(coords: Tuple[int, int], screen_size: Tuple[int, int]) -> bool:
    """Ensure target click coordinates are within screen boundaries."""
    x, y = coords
    max_x, max_y = screen_size
    return 0 <= x < max_x and 0 <= y < max_y

def format_duration(seconds: float) -> str:
    """Format elapsed click session duration into readable timestamp."""
    mins, secs = divmod(int(seconds), 60)
    hours, mins = divmod(mins, 60)
    if hours > 0:
        return f"{hours:02d}:{mins:02d}:{secs:02d}"
    return f"{mins:02d}:{secs:02d}"
