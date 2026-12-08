import logging
import json
from datetime import datetime
from pathlib import Path

# Configure autoclicker logger for session tracking
logger = logging.getLogger('automation-tool-12')
logger.setLevel(logging.INFO)

file_handler = logging.FileHandler('click_history.log')
formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
file_handler.setFormatter(formatter)
logger.addHandler(file_handler)

def save_click_data(click_sequence: list, target_file: str = 'clicks.json') -> bool:
    """Serializes click coordinates and intervals to disk."""
    try:
        data = {
            "timestamp": datetime.now().isoformat(),
            "count": len(click_sequence),
            "sequence": click_sequence
        }
        with open(target_file, 'w') as f:
            json.dump(data, f, indent=4)
        logger.info(f"Successfully saved {len(click_sequence)} events to {target_file}")
        return True
    except (IOError, TypeError) as e:
        logger.error(f"Failed to write click data: {e}")
        return False

def load_click_data(source_file: str) -> list:
    """Deserializes stored click configurations."""
    path = Path(source_file)
    if not path.exists():
        logger.warning(f"Configuration file {source_file} not found")
        return []
    
    try:
        with open(source_file, 'r') as f:
            data = json.load(f)
            return data.get('sequence', [])
    except json.JSONDecodeError:
        logger.error("Corrupted data format in configuration file")
        return []