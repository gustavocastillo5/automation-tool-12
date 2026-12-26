import time
import pyautogui
import random

def safe_click(x: int, y: int, interval: float = 0.1):
    """Move mouse to coordinates and perform a click with randomized delay."""
    pyautogui.moveTo(x, y, duration=0.2)
    time.sleep(interval + random.uniform(0, 0.05))
    pyautogui.click()

def get_screen_center():
    """Retrieve the center coordinates of the primary display."""
    width, height = pyautogui.size()
    return width // 2, height // 2

def wait_for_seconds(duration: float, jitter: bool = True):
    """Pause execution for a specific duration with optional jitter."""
    sleep_time = duration + (random.uniform(0, 0.5) if jitter else 0)
    time.sleep(sleep_time)

def perform_drag(start_pos: tuple, end_pos: tuple):
    """Execute a smooth drag operation between two points."""
    pyautogui.moveTo(start_pos[0], start_pos[1])
    pyautogui.dragTo(end_pos[0], end_pos[1], duration=0.5, button='left')

def check_safety_stop():
    """Abort operation if mouse moves to screen corner."""
    pyautogui.FAILSAFE = True