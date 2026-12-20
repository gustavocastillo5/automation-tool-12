import time
import pyautogui
from typing import Tuple, Optional

class ClickProcessor:
    """Handles mouse automation logic for the clicker."""

    def __init__(self, interval: float = 0.1) -> None:
        """Initialize the processor with a click interval."""
        self.interval: float = interval

    def perform_click(self, coordinates: Tuple[int, int]) -> bool:
        """Executes a mouse click at the specified (x, y) coordinates."""
        try:
            x, y = coordinates
            pyautogui.click(x, y)
            time.sleep(self.interval)
            return True
        except Exception:
            return False

    def batch_click(self, positions: list[Tuple[int, int]], repeats: int = 1) -> None:
        """Repeatedly clicks a sequence of screen coordinates."""
        for _ in range(repeats):
            for pos in positions:
                self.perform_click(pos)

    def get_screen_size(self) -> Tuple[int, int]:
        """Returns the dimensions of the primary monitor."""
        width, height = pyautogui.size()
        return (width, height)

    def validate_position(self, x: int, y: int) -> bool:
        """Checks if coordinates fall within screen boundaries."""
        width, height = self.get_screen_size()
        return 0 <= x <= width and 0 <= y <= height