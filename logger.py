import logging
import os
import sys
from logging.handlers import RotatingFileHandler

def setup_logger(log_file="logs/app.log"):
    """
    Configures a logger with robust error handling for file system edge cases.
    Handles missing directories, permission errors, and ensures console fallback.
    """
    logger = logging.getLogger("autoclicker")
    logger.setLevel(logging.DEBUG)
    formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')

    # Handle directory creation errors
    log_dir = os.path.dirname(os.path.abspath(log_file))
    try:
        if not os.path.exists(log_dir):
            os.makedirs(log_dir, exist_ok=True)
    except (PermissionError, OSError) as e:
        # Edge case: No write access to intended path, use working directory
        log_file = "emergency_fallback.log"

    try:
        # Rotating handler prevents disk space exhaustion
        file_handler = RotatingFileHandler(
            log_file, 
            maxBytes=2*1024*1024, 
            backupCount=2, 
            encoding='utf-8'
        )
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)
    except (PermissionError, IOError):
        # Edge case: Cannot write to file at all, notify via stderr
        sys.stderr.write(f"Warning: Failed to initialize file logging at {log_file}\n")

    # Always provide console output for visibility
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)

    return logger

# Initialize the logger instance safely
try:
    logger = setup_logger()
except Exception as e:
    # Last resort fallback if logger setup itself crashes
    logging.basicConfig(level=logging.INFO)
    logger = logging.getLogger("fallback")
    logger.error(f"Logger initialization failed: {e}")