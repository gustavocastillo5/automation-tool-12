import logging
import pyautogui
from exceptions import ClickerError

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def safe_click(x: int, y: int):
    """Executes a click with boundary and system error handling."""
    try:
        screen_width, screen_height = pyautogui.size()
        
        if not (0 <= x < screen_width and 0 <= y < screen_height):
            raise ClickerError(f"Coordinates ({x}, {y}) outside screen bounds.")
        
        # Fail-safe triggered if mouse moves to corner
        pyautogui.FAILSAFE = True
        pyautogui.click(x=x, y=y)
        
    except pyautogui.FailSafeException:
        logger.error("Fail-safe triggered: mouse moved to corner.")
        raise
    except pyautogui.PyAutoGUIException as e:
        logger.error(f"Internal library error: {e}")
        raise ClickerError("System level click failure") from e
    except Exception as e:
        logger.critical(f"Unexpected error during click: {e}")
        raise ClickerError("Unspecified execution failure") from e

def validate_coordinates(coords: tuple):
    """Validates coordinate types and structure."""
    if not isinstance(coords, tuple) or len(coords) != 2:
        raise ValueError("Coordinates must be a tuple of (x, y)")
    
    if not all(isinstance(i, int) for i in coords):
        raise TypeError("Coordinate values must be integers")
    return True