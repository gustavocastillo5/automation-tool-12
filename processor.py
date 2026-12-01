import time
import requests
import logging

# Configure logger for automation-tool-12
logger = logging.getLogger(__name__)

def execute_with_retry(func, retries=3, delay=2, *args, **kwargs):
    """
    Executes a network-dependent function with exponential backoff.
    Designed for reliable automation in 'automation-tool-12'.
    """
    attempt = 0
    while attempt < retries:
        try:
            return func(*args, **kwargs)
        except (requests.exceptions.RequestException, ConnectionError) as e:
            attempt += 1
            if attempt == retries:
                logger.error(f"Final attempt failed for {func.__name__}: {e}")
                raise
            
            wait_time = delay * (2 ** (attempt - 1))
            logger.warning(f"Attempt {attempt} failed, retrying in {wait_time}s...")
            time.sleep(wait_time)

def fetch_remote_config(url):
    """
    Wrapper to fetch autoclicker configuration with retries.
    """
    def _request():
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.json()

    return execute_with_retry(_request)

if __name__ == "__main__":
    # Example usage for the autoclicker module
    logging.basicConfig(level=logging.INFO)
    try:
        config = fetch_remote_config("https://api.automation-tool-12.com/config")
        print(f"Loaded config: {config}")
    except Exception as e:
        print(f"Critical failure: {e}")