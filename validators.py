def validate_click_params(interval, iterations):
    """
    Validates input parameters for the autoclicker loop.
    Returns (bool, str) tuple indicating status and error message.
    """
    if not isinstance(interval, (int, float)) or interval < 0.01:
        return False, "Interval must be a float or int greater than 0.01 seconds"

    if not isinstance(iterations, int) or iterations < -1:
        return False, "Iterations must be a positive integer or -1 for infinite"

    return True, "Validation successful"

def get_sanitized_input(prompt, expected_type=int):
    """
    Helper to force input type consistency during runtime.
    """
    try:
        user_val = input(prompt)
        return expected_type(user_val)
    except ValueError:
        return None

def check_bounds(value, min_val, max_val):
    """
    Verifies coordinates are within screen resolution bounds.
    """
    if min_val <= value <= max_val:
        return True
    return False