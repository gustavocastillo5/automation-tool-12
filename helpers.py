import time
from typing import Tuple, Optional

def calculate_delay(cps: float) -> float:
    """Calculate the sleep time in seconds between clicks based on CPS."""
    if cps <= 0:
        raise ValueError("Clicks per second (CPS) must be greater than zero.")
    return 1.0 / cps

def validate_coordinates(x: int, y: int, screen_size: Tuple[int, int]) -> bool:
    """Validate that click coordinates fall within screen boundaries."""
    max_width, max_height = screen_size
    return 0 <= x <= max_width and 0 <= y <= max_height

def format_elapsed_time(start_time: float) -> str:
    """Format the elapsed autoclicker session time into a readable string."""
    elapsed = time.time() - start_time
    minutes = int(elapsed // 60)
    seconds = int(elapsed % 60)
    milliseconds = int((elapsed % 1) * 1000)
    return f"{minutes:02d}:{seconds:02d}.{milliseconds:03d}"

def clamp_value(value: int, minimum: int, maximum: int) -> int:
    """Clamp an integer value between a specified minimum and maximum."""
    return max(minimum, min(value, maximum))
