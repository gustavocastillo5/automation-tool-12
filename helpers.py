import time
import logging
from typing import Tuple

# Configure module logging
logger = logging.getLogger('automation-tool-12')

def get_safe_coordinates(x: int, y: int, max_x: int, max_y: int) -> Tuple[int, int]:
    """Constrains click coordinates to screen bounds."""
    clean_x = max(0, min(x, max_x))
    clean_y = max(0, min(y, max_y))
    return clean_x, clean_y

def delay_execution(seconds: float) -> None:
    """Wrapper for sleep to ensure stability."""
    if seconds > 0:
        time.sleep(seconds)

def format_interval(ms: int) -> float:
    """Converts milliseconds to seconds for system calls."""
    return max(0.001, ms / 1000.0)

def validate_interval(interval: float) -> bool:
    """Ensures click interval is within safe operating range."""
    return 0.01 <= interval <= 60.0

def log_action(message: str) -> None:
    """Standardized logging format for automation steps."""
    timestamp = time.strftime('%H:%M:%S')
    logger.info(f"[{timestamp}] {message}")