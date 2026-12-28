import time
import functools
import logging

logger = logging.getLogger('automation-tool-12')

def retry_operation(max_retries=3, delay=1.0, backoff=2.0):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            current_delay = delay
            for attempt in range(1, max_retries + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if attempt == max_retries:
                        logger.error(f'Operation {func.__name__} failed after {max_retries} attempts: {e}')
                        raise
                    
                    logger.warning(f'Attempt {attempt} failed for {func.__name__}: {e}. Retrying in {current_delay}s...')
                    time.sleep(current_delay)
                    current_delay *= backoff
            return None
        return wrapper
    return decorator

def safe_request_handler(request_func, *args, **kwargs):
    @retry_operation(max_retries=3, delay=0.5)
    def execute():
        return request_func(*args, **kwargs)
    
    try:
        return execute()
    except Exception as exc:
        logger.critical(f'Critical network failure during execution: {exc}')
        return None
