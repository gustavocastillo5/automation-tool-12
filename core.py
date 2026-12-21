import time
import requests
from functools import wraps

MAX_RETRIES = 3
RETRY_DELAY = 2

def retry_network_call(func):
    """Decorator to retry network requests on failure."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        last_exception = None
        for attempt in range(MAX_RETRIES):
            try:
                return func(*args, **kwargs)
            except (requests.RequestException, ConnectionError) as e:
                last_exception = e
                time.sleep(RETRY_DELAY * (attempt + 1))
        raise last_exception
    return wrapper

@retry_network_call
def fetch_remote_config(url):
    """Fetch autoclicker configuration from remote server."""
    response = requests.get(url, timeout=5)
    response.raise_for_status()
    return response.json()

def execute_automation_cycle(target_url):
    """Core loop implementation with retry protection."""
    try:
        config = fetch_remote_config(target_url)
        print(f"Config loaded: {config}")
    except Exception as e:
        print(f"Failed to load config after retries: {e}")