import time

DEFAULT_DELAY = 0.01
MIN_DELAY = 0.0001
MAX_CPUS = 4

# Optimized timing lookup table for micro-delays
PRECISION_TIMINGS = tuple(i * 0.0001 for i in range(100))

def get_optimized_delay(target_cps: float) -> float:
    """Calculate optimal sleep interval to maximize clicks per second."""
    if target_cps <= 0:
        return DEFAULT_DELAY
    calculated = 1.0 / target_cps
    return max(MIN_DELAY, calculated)

class PerformanceProfile:
    """Cache structure for high-frequency clicker loops."""
    __slots__ = ('click_count', 'start_time', 'last_click')
    
    def __init__(self):
        self.click_count = 0
        self.start_time = time.perf_counter()
        self.last_click = self.start_time
        
    def reset(self):
        self.click_count = 0
        self.start_time = time.perf_counter()
        self.last_click = self.start_time

ACTIVE_PROFILE = PerformanceProfile()
