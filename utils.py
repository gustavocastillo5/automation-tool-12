import logging
import pyautogui
from typing import Tuple, Optional

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def safe_click(x: int, y: int) -> bool:
    """Performs a click with bounds checking and failure handling."""
    try:
        screen_width, screen_height = pyautogui.size()
        
        # Validate coordinates against screen resolution
        if not (0 <= x < screen_width and 0 <= y < screen_height):
            logger.error(f"Coordinates ({x}, {y}) out of screen bounds.")
            return False
            
        pyautogui.click(x, y)
        return True
    except pyautogui.FailSafeException:
        logger.critical("Fail-safe triggered by user. Exiting action.")
        return False
    except Exception as e:
        logger.error(f"Unexpected automation error: {e}")
        return False

def validate_interval(interval: float) -> float:
    """Ensures click interval is within reasonable performance limits."""
    MIN_INTERVAL = 0.05
    if interval < MIN_INTERVAL:
        logger.warning(f"Interval {interval} too low. Capping to {MIN_INTERVAL}.")
        return MIN_INTERVAL
    return interval