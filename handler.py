import logging
import pyautogui
import time

# Configure logging for automation failures
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger('automation-tool-12')

def safe_click(x: int, y: int, interval: float = 0.1) -> bool:
    """Executes a mouse click with boundary and system checks."""
    try:
        # Validate screen boundaries to prevent invalid clicks
        screen_width, screen_height = pyautogui.size()
        if not (0 <= x < screen_width and 0 <= y < screen_height):
            logger.error(f"coordinates ({x}, {y}) out of screen bounds")
            return False

        # Fail-safe: move mouse to corner to abort script
        pyautogui.FAILSAFE = True
        
        pyautogui.click(x, y)
        time.sleep(interval)
        return True

    except pyautogui.FailSafeException:
        logger.warning("fail-safe triggered by user intervention")
        return False
    except pyautogui.PyAutoGUIException as e:
        logger.error(f"pyautogui system error: {e}")
        return False
    except Exception as e:
        logger.critical(f"unexpected runtime failure: {e}")
        return False