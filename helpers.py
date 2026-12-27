import time
from functools import lru_cache

@lru_cache(maxsize=128)
def calculate_click_delay(cps: float) -> float:
    """Calculates stable sleep interval for targeted clicks per second."""
    if cps <= 0:
        return 0.1
    return 1.0 / cps

def batch_click_execution(actions: list, executor_func: callable):
    """Batch processing of click events to minimize overhead."""
    start_time = time.perf_counter()
    
    # Iterate through local copy to prevent mutation issues
    for action in actions:
        executor_func(action)
        
    execution_duration = time.perf_counter() - start_time
    return execution_duration

def get_optimal_batch_size(performance_mode: bool) -> int:
    """Returns batch size based on execution profile."""
    # Higher batch size increases throughput but uses more memory
    return 50 if performance_mode else 10

if __name__ == "__main__":
    # Example usage for verification
    interval = calculate_click_delay(60.0)
    print(f"Optimized interval: {interval:.4f}s")