import pyautogui
import time
import random
from typing import Tuple

def perform_click(x: int, y: int, interval: float = 0.1) -> None:
    """Executes a mouse click at specified coordinates."""
    pyautogui.click(x=x, y=y)
    time.sleep(interval)

def perform_randomized_click(x: int, y: int, variation: int = 5) -> None:
    """Executes a click with small spatial jitter to simulate human input."""
    rx = x + random.randint(-variation, variation)
    ry = y + random.randint(-variation, variation)
    pyautogui.click(x=rx, y=ry)

def drag_to_coordinate(start: Tuple[int, int], end: Tuple[int, int], duration: float = 0.5) -> None:
    """Simulates a drag and drop operation between two points."""
    pyautogui.moveTo(start[0], start[1])
    pyautogui.dragTo(end[0], end[1], duration=duration, button='left')

def safety_sleep(min_sec: float, max_sec: float) -> None:
    """Waits for a random interval to mimic human reaction time."""
    time.sleep(random.uniform(min_sec, max_sec))

def check_pixel_match(x: int, y: int, expected_rgb: Tuple[int, int, int], tolerance: int = 10) -> bool:
    """Verifies if pixel color matches expected values within a threshold."""
    current_rgb = pyautogui.pixel(x, y)
    return all(abs(c1 - c2) <= tolerance for c1, c2 in zip(current_rgb, expected_rgb))