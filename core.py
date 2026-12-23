import time
import requests
from functools import wraps

def retry_operation(max_retries=3, delay=2):
    """Decorator for retrying network operations on failure."""
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            last_exception = None
            for attempt in range(max_retries):
                try:
                    return func(*args, **kwargs)
                except (requests.RequestException, ConnectionError) as e:
                    last_exception = e
                    time.sleep(delay * (attempt + 1))
            raise last_exception
        return wrapper
    return decorator

@retry_operation(max_retries=3)
def fetch_remote_config(url):
    """Fetch automation settings from a remote server."""
    response = requests.get(url, timeout=5)
    response.raise_for_status()
    return response.json()

if __name__ == '__main__':
    # Example usage for autoclicker configuration sync
    TARGET_URL = "https://api.automation-tool-12.com/v1/config"
    try:
        config = fetch_remote_config(TARGET_URL)
        print(f"Loaded config: {config}")
    except Exception as e:
        print(f"Critical failure: {e}")