import pyautogui
import time
import random

def perform_click(x: int, y: int, interval: float = 0.1):
    """Moves mouse to coordinates and performs a click."""
    pyautogui.moveTo(x, y)
    pyautogui.click()
    time.sleep(interval)

def perform_rapid_clicks(x: int, y: int, count: int, delay: float):
    """Executes a sequence of clicks with random jitter."""
    for _ in range(count):
        jitter_x = random.randint(-2, 2)
        jitter_y = random.randint(-2, 2)
        pyautogui.click(x + jitter_x, y + jitter_y)
        time.sleep(delay)

def smart_drag(start_pos: tuple, end_pos: tuple, duration: float = 0.5):
    """Smooth mouse dragging movement between two points."""
    pyautogui.moveTo(*start_pos)
    pyautogui.dragTo(*end_pos, duration=duration, tween=pyautogui.easeInOutQuad)

def validate_screen_bounds(x: int, y: int) -> bool:
    """Checks if coordinates are within primary monitor resolution."""
    screen_width, screen_height = pyautogui.size()
    return 0 <= x <= screen_width and 0 <= y <= screen_height