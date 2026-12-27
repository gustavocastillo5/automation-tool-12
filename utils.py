import time
import functools
import logging

logger = logging.getLogger('automation-tool-12')

def retry_operation(max_retries=3, delay=1.0, backoff=2.0):
    """Decorator to retry network or click operations upon failure."""
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            current_delay = delay
            for attempt in range(1, max_retries + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if attempt == max_retries:
                        logger.error(f"Operation '{func.__name__}' failed after {max_retries} attempts: {e}")
                        raise
                    
                    logger.warning(f"Attempt {attempt} for '{func.__name__}' failed: {e}. Retrying in {current_delay}s...")
                    time.sleep(current_delay)
                    current_delay *= backoff
            return None
        return wrapper
    return decorator

def safe_execute(func, *args, default=None, **kwargs):
    """Execute a function safely, returning a default value on exception."""
    try:
        return func(*args, **kwargs)
    except Exception as e:
        logger.error(f"Safe execution caught error in {func.__name__}: {e}")
        return default
