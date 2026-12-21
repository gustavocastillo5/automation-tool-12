import logging
import pyautogui
import time

# Configure logger for automation monitoring
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger('processor')

def perform_click(x: int, y: int, delay: float = 0.5):
    """Executes a click event with basic safety bounds validation."""
    try:
        # Validate coordinates against screen resolution
        screen_width, screen_height = pyautogui.size()
        
        if not (0 <= x <= screen_width and 0 <= y <= screen_height):
            raise ValueError(f"Coordinates ({x}, {y}) out of bounds")
            
        # Execute action with failure monitoring
        pyautogui.click(x, y)
        time.sleep(delay)
        logger.info(f"Successfully clicked at {x}, {y}")
        
    except pyautogui.FailSafeException:
        logger.error("Fail-safe triggered: process aborted by user")
    except ValueError as ve:
        logger.warning(f"Validation error: {ve}")
    except Exception as e:
        logger.critical(f"Unexpected error during execution: {e}")

def batch_click_sequence(coords: list):
    """Processes a list of coordinate tuples for automation."""
    if not isinstance(coords, list) or not coords:
        logger.error("Invalid input: coordinate sequence expected")
        return

    for point in coords:
        if len(point) != 2:
            continue
        perform_click(point[0], point[1])