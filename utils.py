import time
import pyautogui
import random

def safe_click(x: int, y: int, interval: float = 0.1):
    """Performs a click with a randomized delay."""
    pyautogui.moveTo(x, y)
    time.sleep(interval + random.uniform(0.01, 0.05))
    pyautogui.click()

def get_screen_center():
    """Returns the center coordinates of the primary display."""
    width, height = pyautogui.size()
    return width // 2, height // 2

def sleep_jitter(seconds: float, variance: float = 0.2):
    """Sleeps for a duration with added random jitter."""
    jitter = random.uniform(-variance, variance)
    time.sleep(max(0, seconds + jitter))

def move_mouse_smooth(x: int, y: int, duration: float = 0.5):
    """Moves the mouse to target using ease-in-out."""
    pyautogui.moveTo(x, y, duration=duration, tween=pyautogui.easeInOutQuad)

def check_pixel_match(x: int, y: int, color: tuple, tolerance: int = 10):
    """Checks if pixel matches target color within tolerance."""
    current = pyautogui.pixel(x, y)
    return all(abs(c - t) <= tolerance for c, t in zip(current, color))