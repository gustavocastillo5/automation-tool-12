import time
import logging
from functools import wraps

# Set up logger for automation-tool-12
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger('automation-tool-12')

def retry_operation(max_attempts=3, delay=2):
    """Decorator to implement exponential backoff retry logic."""
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            attempts = 0
            while attempts < max_attempts:
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    attempts += 1
                    if attempts >= max_attempts:
                        logger.error(f"Final attempt failed for {func.__name__}: {e}")
                        raise
                    
                    wait_time = delay * (2 ** (attempts - 1))
                    logger.warning(f"Attempt {attempts} failed for {func.__name__}. Retrying in {wait_time}s...")
                    time.sleep(wait_time)
        return wrapper
    return decorator

@retry_operation(max_attempts=3, delay=1)
def fetch_remote_config():
    """Example network-dependent operation for autoclicker settings."""
    # Simulating a network call that might fail
    logger.info("Attempting to fetch remote configuration...")
    raise ConnectionError("Network request timed out")