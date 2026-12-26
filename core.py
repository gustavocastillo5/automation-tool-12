import pyautogui
import time
from typing import Tuple

def perform_click(coords: Tuple[int, int], interval: float = 0.1) -> bool:
    """
    Executes a mouse click at specified coordinates.

    Args:
        coords: A tuple containing (x, y) screen coordinates.
        interval: Seconds to wait after the click action.

    Returns:
        True if click was successful, False otherwise.
    """
    try:
        pyautogui.click(coords[0], coords[1])
        time.sleep(interval)
        return True
    except pyautogui.FailSafeException:
        return False

def run_automation_loop(clicks: int, target: Tuple[int, int]) -> None:
    """
    Runs the autoclicker loop for a set number of iterations.

    Args:
        clicks: The total number of clicks to execute.
        target: The (x, y) target location.
    """
    for i in range(clicks):
        success = perform_click(target)
        if not success:
            break

if __name__ == "__main__":
    # Default testing configuration
    target_pos: Tuple[int, int] = (500, 500)
    run_automation_loop(10, target_pos)