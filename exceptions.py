class ValidationError(Exception):
    """Custom exception for configuration or input errors."""
    pass

def validate_click_params(interval, count):
    """
    Validates input parameters for the autoclicker loop.
    
    Args:
        interval (float): Seconds between clicks.
        count (int): Number of clicks to perform.

    Raises:
        ValidationError: If inputs are non-positive.
    """
    if not isinstance(interval, (int, float)) or interval <= 0:
        raise ValidationError(f"Interval must be a positive number, got {interval}")
    
    if not isinstance(count, int) or count < 0:
        raise ValidationError(f"Count must be a non-negative integer, got {count}")

def validate_coordinates(x, y):
    """
    Ensures screen coordinates are within reasonable bounds.
    """
    if not isinstance(x, int) or not isinstance(y, int):
        raise ValidationError("Coordinates must be integers")
    
    if x < 0 or y < 0:
        raise ValidationError(f"Coordinates cannot be negative: ({x}, {y})")