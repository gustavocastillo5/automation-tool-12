import time
import logging
from typing import Callable, Any, Optional

logger = logging.getLogger(__name__)

def execute_with_retry(func: Callable, max_attempts: int = 3, delay: float = 1.0, *args, **kwargs) -> Any:
    """
    executes a function with exponential backoff on failure
    suitable for unstable network operations
    """
    last_exception = None
    
    for attempt in range(1, max_attempts + 1):
        try:
            return func(*args, **kwargs)
        except Exception as e:
            last_exception = e
            logger.warning(f"attempt {attempt} failed: {e}. retrying in {delay}s...")
            
            if attempt < max_attempts:
                time.sleep(delay)
                delay *= 2  # exponential backoff
            
    logger.error(f"operation failed after {max_attempts} attempts")
    raise last_exception

def network_safe_call(action: Callable, *args, **kwargs) -> Optional[Any]:
    """
    wrapper for network tasks requiring automatic retry logic
    """
    try:
        return execute_with_retry(action, *args, **kwargs)
    except Exception:
        # return none if operation is permanently exhausted
        return None