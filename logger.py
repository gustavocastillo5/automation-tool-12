import logging
from logging.handlers import RotatingFileHandler
import os

def setup_logger(name='automation-tool-12', log_file='automation.log'):
    """
    Configures a rotating file logger for tracking autoclicker actions.
    """
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)

    # Prevent duplicate handlers if function is called multiple times
    if not logger.handlers:
        # Ensure logs directory exists
        log_dir = 'logs'
        os.makedirs(log_dir, exist_ok=True)
        
        # Define file handler with 5MB rotation and 3 backups
        handler = RotatingFileHandler(
            os.path.join(log_dir, log_file), 
            maxBytes=5*1024*1024, 
            backupCount=3
        )
        
        # Set formatting for console and file
        formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        handler.setFormatter(formatter)
        logger.addHandler(handler)
        
        # Stream to console for visibility during execution
        console = logging.StreamHandler()
        console.setFormatter(formatter)
        logger.addHandler(console)

    return logger