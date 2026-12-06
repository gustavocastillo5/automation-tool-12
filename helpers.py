import time
import pyautogui
import logging

def click_at_position(x, y, button='left', clicks=1, interval=0.0):
    """Perform mouse click at specific screen coordinates."""
    try:
        pyautogui.click(x=x, y=y, button=button, clicks=clicks, interval=interval)
    except Exception as e:
        logging.error(f"failed to click at {x}, {y}: {e}")

def safe_move_to(x, y, duration=0.25):
    """Move mouse smoothly to target with safety checks."""
    try:
        pyautogui.moveTo(x, y, duration=duration)
    except pyautogui.FailSafeException:
        logging.warning("failsafe triggered during mouse movement")

def get_screen_center():
    """Calculate center point of the primary display."""
    width, height = pyautogui.size()
    return width // 2, height // 2

def sleep_random(min_seconds, max_seconds):
    """Wait for a random duration to simulate human input."""
    import random
    time.sleep(random.uniform(min_seconds, max_seconds))

def validate_coordinates(x, y):
    """Check if coordinates are within current screen bounds."""
    width, height = pyautogui.size()
    return 0 <= x <= width and 0 <= y <= height