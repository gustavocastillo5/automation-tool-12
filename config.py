import os

class Config:
    """Centralized configuration management for automation-tool-12."""
    
    def __init__(self):
        self.click_interval = float(os.getenv('CLICK_INTERVAL', 0.1))
        self.max_threads = int(os.getenv('MAX_THREADS', 4))
        self.log_path = 'automation.log'
        self.retry_limit = 3
        self.debug_mode = True

    @property
    def settings(self) -> dict:
        """Return current configuration as a dictionary."""
        return {
            "interval": self.click_interval,
            "threads": self.max_threads,
            "log": self.log_path,
            "retries": self.retry_limit
        }

    def update_interval(self, new_val: float) -> None:
        """Update interval with basic validation."""
        if new_val > 0:
            self.click_interval = new_val

def get_config() -> Config:
    """Factory method for config retrieval."""
    return Config()