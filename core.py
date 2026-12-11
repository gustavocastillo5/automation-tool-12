import pyautogui
import time
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger('automation-tool-12')

def run_clicker(clicks: int, interval: float):
    """Executes clicks with boundary and safety checks."""
    if not isinstance(clicks, int) or clicks <= 0:
        logger.error("Invalid click count provided")
        return
    
    if interval < 0.01:
        logger.warning("Interval too low, clamping to 0.01s")
        interval = 0.01

    try:
        for i in range(clicks):
            # Safety break: move mouse to corner to abort
            pyautogui.FAILSAFE = True
            pyautogui.click()
            time.sleep(interval)
            
    except pyautogui.FailSafeException:
        logger.critical("Fail-safe triggered: mouse moved to corner")
    except Exception as e:
        logger.error(f"Unexpected automation failure: {e}")

if __name__ == '__main__':
    # Example execution with basic error handling
    run_clicker(10, 0.5)