import logging

# Configuration constraints for the autoclicker
MIN_INTERVAL = 0.05
MAX_INTERVAL = 60.0

def validate_click_params(interval: float, iterations: int) -> bool:
    """
    Ensures input parameters are within safe operating bounds.
    """
    if not isinstance(interval, (int, float)) or not isinstance(iterations, int):
        logging.error("Invalid data types provided for click parameters.")
        return False

    if not (MIN_INTERVAL <= interval <= MAX_INTERVAL):
        logging.error(f"Interval {interval} out of bounds ({MIN_INTERVAL}-{MAX_INTERVAL}).")
        return False

    if iterations < 0:
        logging.error("Iteration count cannot be negative.")
        return False

    return True

def sanitize_coordinates(x: int, y: int, screen_width: int, screen_height: int) -> bool:
    """
    Checks if coordinates fall within the display dimensions.
    """
    if not (0 <= x <= screen_width and 0 <= y <= screen_height):
        logging.error(f"Coordinates ({x}, {y}) outside screen bounds.")
        return False
    return True