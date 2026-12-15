import logging
import time
from typing import Callable, Any

logger = logging.getLogger(__name__)

def safe_execute(func: Callable, *args: Any, **kwargs: Any) -> Any:
    """Executes a click action with robust error handling."""
    try:
        return func(*args, **kwargs)
    except PermissionError as e:
        logger.error(f"Insufficient privileges for action: {e}")
    except ValueError as e:
        logger.error(f"Invalid coordinates or parameters: {e}")
    except Exception as e:
        logger.critical(f"Unexpected error during automation: {e}")
    return None

def validate_interval(interval: float) -> float:
    """Ensures click intervals are within safe operating bounds."""
    MIN_INTERVAL = 0.01
    MAX_INTERVAL = 60.0
    
    if not isinstance(interval, (int, float)):
        logger.warning("Invalid type for interval, defaulting to 1.0s")
        return 1.0
    
    if interval < MIN_INTERVAL:
        logger.warning(f"Interval {interval} too low, clamping to {MIN_INTERVAL}")
        return MIN_INTERVAL
    
    if interval > MAX_INTERVAL:
        logger.warning(f"Interval {interval} too high, clamping to {MAX_INTERVAL}")
        return MAX_INTERVAL
        
    return float(interval)

def retry_operation(operation: Callable, retries: int = 3) -> bool:
    """Retries a failed operation with exponential backoff."""
    for i in range(retries):
        try:
            return operation()
        except Exception:
            time.sleep(2 ** i)
    return False