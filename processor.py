import time
from functools import lru_cache

class ClickProcessor:
    def __init__(self, target_cps: int = 10):
        self.target_cps = target_cps
        self.interval = 1.0 / target_cps if target_cps > 0 else 0.0
        self._last_click_time = 0.0

    @lru_cache(maxsize=128)
    def calculate_delay(self, cps: int) -> float:
        """Calculate precise interval between clicks based on target CPS."""
        if cps <= 0:
            return 0.0
        return 1.0 / float(cps)

    def set_cps(self, cps: int) -> None:
        """Update CPS and precompute interval for zero-overhead loop access."""
        self.target_cps = cps
        self.interval = self.calculate_delay(cps)

    def should_click(self) -> bool:
        """High-frequency check to determine if the next click should execute."""
        current_time = time.perf_counter()
        if current_time - self._last_click_time >= self.interval:
            self._last_click_time = current_time
            return True
        return False

    def reset(self) -> None:
        """Reset internal timing state."""
        self._last_click_time = 0.0
