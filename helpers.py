import pyautogui
import time
import random
from typing import Tuple

def move_mouse_smooth(x: int, y: int, duration: float = 0.25):
    """moves mouse to target with slight randomization."""
    target_x = x + random.randint(-1, 1)
    target_y = y + random.randint(-1, 1)
    pyautogui.moveTo(target_x, target_y, duration=duration, tween=pyautogui.easeInOutQuad)

def perform_click(button: str = 'left', interval: float = 0.1):
    """performs a standard mouse click with safety delay."""
    pyautogui.click(button=button)
    time.sleep(interval)

def get_safe_position() -> Tuple[int, int]:
    """returns current coordinates of the mouse cursor."""
    return pyautogui.position()

def batch_click(coordinates: list, delay: float = 0.5):
    """executes sequential clicks across provided coordinate list."""
    for x, y in coordinates:
        move_mouse_smooth(x, y)
        perform_click()
        time.sleep(delay)

def validate_screen_bounds(x: int, y: int) -> bool:
    """checks if coordinates are within primary monitor size."""
    width, height = pyautogui.size()
    return 0 <= x < width and 0 <= y < height