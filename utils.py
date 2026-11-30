import time
import random
import pyautogui

def sleep_random(min_seconds: float, max_seconds: float) -> None:
    """Pauses execution for a random duration to mimic human behavior."""
    delay = random.uniform(min_seconds, max_seconds)
    time.sleep(delay)

def safe_click(x: int, y: int, clicks: int = 1) -> bool:
    """Attempts to click at coordinates with basic safety checks."""
    try:
        pyautogui.click(x=x, y=y, clicks=clicks)
        return True
    except pyautogui.FailSafeException:
        return False

def get_screen_center() -> tuple:
    """Retrieves the center coordinates of the primary monitor."""
    width, height = pyautogui.size()
    return (width // 2, height // 2)

def validate_coordinates(x: int, y: int) -> bool:
    """Checks if coordinates are within current screen bounds."""
    width, height = pyautogui.size()
    return 0 <= x < width and 0 <= y < height

def perform_drag(start_x: int, start_y: int, end_x: int, end_y: int) -> None:
    """Executes a smooth drag operation between two points."""
    pyautogui.moveTo(start_x, start_y)
    pyautogui.dragTo(end_x, end_y, duration=0.5, button='left')