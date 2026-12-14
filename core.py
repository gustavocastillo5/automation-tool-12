import pyautogui
import time
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger('automation-tool-12')

def execute_click(x: int, y: int, interval: float = 0.1):
    """Perform mouse click with boundary and safety validation."""
    try:
        screen_width, screen_height = pyautogui.size()
        
        if not (0 <= x <= screen_width and 0 <= y <= screen_height):
            raise ValueError(f"Coordinates ({x}, {y}) out of screen bounds")
            
        pyautogui.moveTo(x, y)
        pyautogui.click()
        time.sleep(interval)
        
    except pyautogui.FailSafeException:
        logger.critical("Fail-safe triggered: process aborted")
        raise
    except ValueError as e:
        logger.error(f"Invalid input: {e}")
    except Exception as e:
        logger.error(f"Unexpected error during execution: {e}")

def run_sequence(coords: list):
    """Process coordinate list with error resilience."""
    for i, (x, y) in enumerate(coords):
        try:
            execute_click(x, y)
        except Exception:
            logger.warning(f"Skipping coordinate at index {i} due to error")
            continue