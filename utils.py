import time
from functools import lru_cache

@lru_cache(maxsize=128)
def calculate_click_delay(cps: float) -> float:
    """Calculates the precise interval in seconds for target clicks per second."""
    if cps <= 0:
        return 1.0
    return 1.0 / cps

class ClickOptimizer:
    """Batch processing utility to minimize system overhead during execution."""
    def __init__(self, buffer_size: int = 50):
        self.buffer_size = buffer_size
        self.event_queue = []

    def process_batch(self, action_func, *args):
        """Executes events in optimized batches to reduce loop latency."""
        self.event_queue.append((action_func, args))
        
        if len(self.event_queue) >= self.buffer_size:
            self._flush(self.event_queue)

    def _flush(self, queue):
        """Executes pending click actions and clears the buffer."""
        for func, args in queue:
            func(*args)
        queue.clear()

    def get_system_precision(self) -> float:
        """Determines the current system sleep precision overhead."""
        start = time.perf_counter()
        time.sleep(0.001)
        return time.perf_counter() - start