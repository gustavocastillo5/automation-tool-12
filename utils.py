import time
import random
import functools
import logging

logger = logging.getLogger('autoclicker.utils')

def with_retry(max_attempts=3, initial_delay=1.0, backoff_factor=2.0, exceptions=(Exception,)):
    """
    Decorator to retry a function call using exponential backoff logic.
    Useful for network-dependent tasks like checking for updates or telemetry.
    """
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            attempt = 0
            delay = initial_delay
            
            while attempt < max_attempts:
                try:
                    return func(*args, **kwargs)
                except exceptions as e:
                    attempt += 1
                    if attempt >= max_attempts:
                        logger.error(f"Final attempt failed for {func.__name__}: {e}")
                        raise
                    
                    # Jitter prevents synchronized retries from multiple instances
                    jitter = random.uniform(0, 0.1 * delay)
                    sleep_time = delay + jitter
                    
                    logger.warning(
                        f"Attempt {attempt}/{max_attempts} failed: {e}. "
                        f"Retrying in {sleep_time:.2f} seconds..."
                    )
                    
                    time.sleep(sleep_time)
                    delay *= backoff_factor
            return None
        return wrapper
    return decorator

@with_retry(max_attempts=4, initial_delay=2.0)
def fetch_server_status(url="https://api.github.com"):
    """
    Network operation to verify connectivity before starting automation sequences.
    """
    import urllib.request
    import urllib.error
    
    try:
        with urllib.request.urlopen(url, timeout=5) as response:
            return response.getcode() == 200
    except (urllib.error.URLError, TimeoutError) as e:
        raise ConnectionError(f"Server unreachable: {e}")