import logging
import sys
from pathlib import Path

# Configure global logging settings for automation-tool-12
def setup_logger(name: str = "autoclicker") -> logging.Logger:
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)

    # Prevent duplicate handlers if logger is re-initialized
    if not logger.handlers:
        formatter = logging.Formatter(
            "%(asctime)s [%(levelname)s] %(name)s: %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S"
        )

        # Output to stdout for console visibility
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setFormatter(formatter)
        logger.addHandler(console_handler)

        # Log to local file for debugging session persistence
        log_dir = Path("logs")
        log_dir.mkdir(exist_ok=True)
        file_handler = logging.FileHandler(log_dir / "runtime.log")
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

    return logger

# Shared logger instance for module imports
app_logger = setup_logger("automation-tool-12")