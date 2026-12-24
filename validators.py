class ValidationError(Exception):
    """Custom exception for configuration errors."""
    pass

def validate_click_settings(interval, clicks):
    """
    Validates user input for autoclicker configuration.
    Ensures values are positive and within reasonable limits.
    """
    if not isinstance(interval, (int, float)) or interval < 0.01:
        raise ValidationError("Interval must be a number at least 0.01 seconds.")
    
    if not isinstance(clicks, int) or clicks < 0:
        raise ValidationError("Click count must be a non-negative integer.")
    
    return True

def validate_coordinate_range(x, y, screen_width, screen_height):
    """
    Ensures coordinates are within screen bounds.
    """
    if not (0 <= x <= screen_width and 0 <= y <= screen_height):
        raise ValidationError(f"Coordinates ({x}, {y}) out of screen bounds.")
    return True
