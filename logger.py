import logging
import sys
from pathlib import Path

# configure logging for automation-tool-12
LOG_DIR = Path("logs")
LOG_DIR.mkdir(exist_ok=True)

def get_logger(name: str) -> logging.Logger:
    """initializes standardized logger instance"""
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)

    if not logger.handlers:
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )

        # console output
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setFormatter(formatter)
        logger.addHandler(console_handler)

        # file output
        file_handler = logging.FileHandler(LOG_DIR / "automation.log")
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

    return logger

# setup root application logger
app_logger = get_logger("automation-tool-12")