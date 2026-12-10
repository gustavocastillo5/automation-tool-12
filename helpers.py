import time
import pyautogui
import random

def click_at(x, y, interval=0.1):
    """Performs a click at specific coordinates with a small delay."""
    pyautogui.moveTo(x, y)
    time.sleep(interval)
    pyautogui.click()

def random_jitter(x, y, range_val=5):
    """Adds small random offset to coordinates for human-like behavior."""
    offset_x = random.randint(-range_val, range_val)
    offset_y = random.randint(-range_val, range_val)
    return x + offset_x, y + offset_y

def safe_exit():
    """Safety mechanism to stop execution immediately."""
    print("Stopping automation...")
    pyautogui.FAILSAFE = True

def wait_for_seconds(base_seconds, variance=0.2):
    """Pauses execution with a random variance to mimic human timing."""
    sleep_time = base_seconds + random.uniform(-variance, variance)
    time.sleep(max(0, sleep_time))

def get_screen_center():
    """Calculates the center point of the primary display."""
    width, height = pyautogui.size()
    return width // 2, height // 2

def is_pixel_color(x, y, expected_rgb, tolerance=10):
    """Checks if a pixel matches a color within a tolerance."""
    current_rgb = pyautogui.pixel(x, y)
    return all(abs(c1 - c2) <= tolerance for c1, c2 in zip(current_rgb, expected_rgb))