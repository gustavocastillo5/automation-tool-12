import time

class ConfigValidationError(Exception):
    pass

def validate_click_interval(interval: float) -> float:
    """Ensure click interval is within safe and practical limits."""
    try:
        val = float(interval)
    except (TypeError, ValueError):
        raise ConfigValidationError("Click interval must be a valid number")
    
    if val < 0.01:
        raise ConfigValidationError("Click interval cannot be less than 0.01 seconds")
    if val > 3600.0:
        raise ConfigValidationError("Click interval exceeds maximum limit of 3600 seconds")
    return val

def validate_coordinate(x: int, y: int) -> tuple[int, int]:
    """Validate screen coordinate inputs for the autoclicker."""
    try:
        coord_x = int(x)
        coord_y = int(y)
    except (TypeError, ValueError):
        raise ConfigValidationError("Screen coordinates must be integers")
    
    if coord_x < 0 or coord_y < 0:
        raise ConfigValidationError("Screen coordinates cannot be negative")
    
    return coord_x, coord_y

def validate_click_count(count: int) -> int:
    """Validate the total number of clicks requested."""
    try:
        clicks = int(count)
    except (TypeError, ValueError):
        raise ConfigValidationError("Click count must be an integer")
    
    if clicks != -1 and clicks <= 0:
        raise ConfigValidationError("Click count must be positive or -1 for infinite")
    return clicks
