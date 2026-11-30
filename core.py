import time
import logging
from typing import Callable, Any, Optional

logger = logging.getLogger(__name__)

def execute_with_retry(func: Callable, max_retries: int = 3, delay: float = 1.0) -> Any:
    """Executes a network-dependent operation with a simple retry mechanism."""
    attempt = 0
    while attempt < max_retries:
        try:
            return func()
        except Exception as e:
            attempt += 1
            if attempt >= max_retries:
                logger.error(f"Failed after {max_retries} attempts: {e}")
                raise
            
            wait_time = delay * (2 ** (attempt - 1))
            logger.warning(f"Retry {attempt}/{max_retries} after {wait_time}s due to: {e}")
            time.sleep(wait_time)

def fetch_remote_config(url: str, getter: Callable) -> Optional[dict]:
    """Wraps configuration fetching with built-in retry logic."""
    try:
        return execute_with_retry(lambda: getter(url))
    except Exception:
        return None

if __name__ == "__main__":
    # Example usage for the autoclicker remote config sync
    def mock_api_call():
        raise ConnectionError("Server unreachable")
    
    try:
        execute_with_retry(mock_api_call)
    except ConnectionError:
        pass