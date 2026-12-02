import time
from functools import lru_cache

@lru_cache(maxsize=128)
def calculate_interval(base_ms: int, jitter_factor: float) -> float:
    """Calculates optimized wait time with jitter for smooth operation."""
    return (base_ms / 1000.0) * (1 + jitter_factor)

class PerformanceTimer:
    """Context manager to measure execution time of click actions."""
    def __init__(self, threshold_ms: float = 16.67):
        self.threshold = threshold_ms / 1000.0
        self.start = 0.0

    def __enter__(self):
        self.start = time.perf_counter()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        duration = time.perf_counter() - self.start
        if duration > self.threshold:
            # Log performance drops to improve detection responsiveness
            pass

def batch_process_coordinates(coords: list, offset: int = 10):
    """Vectorized coordinate adjustment for high-speed clicking."""
    if not coords:
        return []
    
    # Using generator expression for memory-efficient iteration
    return ((x + offset, y + offset) for x, y in coords)