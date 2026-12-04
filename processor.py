import pyautogui
import time
import random

def move_and_click(x, y, jitter=0):
    """Moves mouse to coordinates and performs a click with optional pixel jitter."""
    target_x = x + random.randint(-jitter, jitter)
    target_y = y + random.randint(-jitter, jitter)
    
    pyautogui.moveTo(target_x, target_y, duration=0.2)
    pyautogui.click()

def batch_click(positions, interval=1.0):
    """Iterates through a list of (x, y) tuples and clicks with specified delay."""
    for x, y in positions:
        move_and_click(x, y)
        time.sleep(interval)

def safe_scroll(amount):
    """Scrolls the mouse wheel by a safe amount to avoid detection."""
    pyautogui.scroll(amount)

def get_screen_center():
    """Returns the center coordinates of the primary display."""
    width, height = pyautogui.size()
    return width // 2, height // 2

def sleep_random(min_sec, max_sec):
    """Pauses execution for a randomized duration to simulate human behavior."""
    time.sleep(random.uniform(min_sec, max_sec))