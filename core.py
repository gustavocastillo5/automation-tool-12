import time
import pyautogui
from functools import lru_cache

# Enable fail-safe and reduce overhead
pyautogui.PAUSE = 0
pyautogui.FAILSAFE = True

class ClickProcessor:
    def __init__(self, interval_ms=10):
        self.interval = interval_ms / 1000.0
        self._last_click = 0.0

    @lru_cache(maxsize=128)
    def get_optimized_coords(self, x: int, y: int):
        """Pre-calculate screen bounds or scaling logic."""
        return int(x), int(y)

    def execute_click(self, x: int, y: int):
        """Executes click with non-blocking timing."""
        now = time.perf_counter()
        if now - self._last_click >= self.interval:
            nx, ny = self.get_optimized_coords(x, y)
            pyautogui.click(x=nx, y=ny, _pause=False)
            self._last_click = now

    def batch_process(self, targets: list):
        """Processing loop with high-precision timing."""
        for tx, ty in targets:
            self.execute_click(tx, ty)

def initialize_engine():
    """Initializes the performance-tuned clicker engine."""
    return ClickProcessor()