import time
import pyautogui
import random

def click_at(x, y, interval=0.1):
    """Perform mouse click at specific coordinates with delay."""
    pyautogui.moveTo(x, y)
    time.sleep(interval)
    pyautogui.click()

def randomized_click(x, y, jitter=5):
    """Perform click with random offset to mimic human input."""
    rx = x + random.randint(-jitter, jitter)
    ry = y + random.randint(-jitter, jitter)
    pyautogui.click(rx, ry)

def safe_sleep(min_sec, max_sec):
    """Sleep for a random duration within a given range."""
    time.sleep(random.uniform(min_sec, max_sec))

def get_screen_center():
    """Calculate the center coordinates of the primary monitor."""
    width, height = pyautogui.size()
    return width // 2, height // 2

def validate_coordinates(x, y):
    """Ensure coordinates are within screen bounds."""
    width, height = pyautogui.size()
    return 0 <= x <= width and 0 <= y <= height