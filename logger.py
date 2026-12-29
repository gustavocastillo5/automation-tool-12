import logging
import os
import sys

# Configure global logging for automation-tool-12
def setup_logger(name='automation-tool-12', log_file='app.log'):
    try:
        logger = logging.getLogger(name)
        logger.setLevel(logging.DEBUG)

        # Ensure log directory existence or fallback
        log_dir = os.path.dirname(log_file)
        if log_dir and not os.path.exists(log_dir):
            os.makedirs(log_dir, exist_ok=True)

        formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')

        # File handler with error resilience
        try:
            file_handler = logging.FileHandler(log_file)
            file_handler.setFormatter(formatter)
            logger.addHandler(file_handler)
        except (PermissionError, IOError) as e:
            sys.stderr.write(f"Logging file access error: {e}\n")

        # Console output for immediate feedback
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setFormatter(formatter)
        logger.addHandler(console_handler)

        return logger
    except Exception as e:
        sys.stderr.write(f"Critical failure initializing logger: {e}\n")
        return logging.getLogger('fallback')

# Singleton logger instance
logger = setup_logger()