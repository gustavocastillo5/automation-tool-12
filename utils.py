import time
import functools
import logging

# Configure logger for automation-tool-12
logger = logging.getLogger('automation-tool-12')

def retry_operation(retries=3, delay=1, backoff=2):
    """Decorator for retrying network operations with exponential backoff."""
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            current_delay = delay
            for attempt in range(retries):
                try:
                    return func(*args, **kwargs)
                except (ConnectionError, TimeoutError) as e:
                    if attempt == retries - 1:
                        logger.error(f'Final attempt {attempt + 1} failed: {e}')
                        raise
                    
                    logger.warning(f'Attempt {attempt + 1} failed. Retrying in {current_delay}s...')
                    time.sleep(current_delay)
                    current_delay *= backoff
            return None
        return wrapper
    return decorator

@retry_operation(retries=3, delay=2)
def fetch_remote_config():
    """Example network operation function."""
    # Placeholder for actual network request logic
    logger.info('Fetching configuration from remote server...')
    return {'status': 'success', 'click_rate': 100}