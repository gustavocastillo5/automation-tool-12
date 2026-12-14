import json
import os


def load_click_profile(filepath: str) -> dict:
    """Load click configuration profile from a JSON file."""
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"Profile file not found: {filepath}")
    
    with open(filepath, 'r', encoding='utf-8') as f:
        try:
            data = json.load(f)
        except json.JSONDecodeError as e:
            raise ValueError(f"Invalid JSON in profile file: {e}")
            
    return data


def save_click_profile(filepath: str, profile_data: dict) -> None:
    """Save current click configuration profile to a JSON file."""
    os.makedirs(os.path.dirname(os.path.abspath(filepath)), exist_ok=True)
    
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(profile_data, f, indent=4)


def calculate_delay(cps: float) -> float:
    """Convert clicks per second (CPS) into sleep delay in seconds."""
    if cps <= 0:
        raise ValueError("CPS must be greater than zero")
    return 1.0 / cps


def validate_coordinates(x: int, y: int, screen_width: int, screen_height: int) -> bool:
    """Ensure click coordinates fall within display boundaries."""
    return (0 <= x <= screen_width) and (0 <= y <= screen_height)
