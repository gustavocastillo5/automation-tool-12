def validate_click_params(interval, count):
    """Validates autoclicker parameters to prevent invalid execution."""
    if not isinstance(interval, (int, float)) or interval < 0.01:
        raise ValueError(f"Invalid interval: {interval}. Must be a float >= 0.01.")
    
    if not isinstance(count, int) or count < -1:
        raise ValueError(f"Invalid count: {count}. Must be an integer >= -1.")
    
    return True

def sanitize_coordinates(x, y, screen_width, screen_height):
    """Ensures coordinates are within screen boundaries."""
    valid_x = max(0, min(x, screen_width))
    valid_y = max(0, min(y, screen_height))
    return (valid_x, valid_y)

def check_process_state(running_flag):
    """Verifies the operational status of the automation loop."""
    if not isinstance(running_flag, bool):
        return False
    return running_flag