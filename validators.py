def validate_click_params(interval, iterations):
    """Validates autoclicker parameters to ensure process stability."""
    if not isinstance(interval, (int, float)) or interval < 0.01:
        raise ValueError("Interval must be a float/int >= 0.01 seconds.")
    
    if not isinstance(iterations, int) or iterations < -1:
        raise ValueError("Iterations must be a non-negative integer or -1 for infinite.")
    
    return True

def validate_coordinates(x, y):
    """Validates screen coordinate integrity."""
    if not isinstance(x, int) or not isinstance(y, int):
        raise TypeError("Coordinates must be integer values.")
    
    if x < 0 or y < 0:
        raise ValueError("Coordinates cannot be negative.")
    
    return True

def sanitize_input(user_input):
    """Cleans raw string input for configuration safety."""
    try:
        cleaned = str(user_input).strip()
        if not cleaned:
            return None
        return cleaned
    except Exception:
        return None