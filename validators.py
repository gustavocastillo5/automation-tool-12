class AutoClickerValidationError(ValueError):
    pass


def validate_coordinates(x: int, y: int, max_x: int = 1920, max_y: int = 1080) -> None:
    """Ensure click coordinates fall within display boundaries."""
    if not isinstance(x, int) or not isinstance(y, int):
        raise AutoClickerValidationError("Coordinates must be integers.")
    
    if x < 0 or y < 0:
        raise AutoClickerValidationError("Coordinates cannot be negative.")
        
    if x > max_x or y > max_y:
        raise AutoClickerValidationError(f"Coordinates ({x}, {y}) exceed screen bounds ({max_x}, {max_y}).")


def validate_interval(interval: float) -> None:
    """Validate click delay interval to prevent system freeze."""
    if not isinstance(interval, (int, float)):
        raise AutoClickerValidationError("Interval must be a numeric value.")
        
    if interval < 0.001:
        raise AutoClickerValidationError("Interval too small, minimum allowed is 0.001 seconds.")


def validate_click_count(count: int) -> None:
    """Validate target repetition count."""
    if not isinstance(count, int):
        raise AutoClickerValidationError("Click count must be an integer.")
        
    if count < -1:
        raise AutoClickerValidationError("Click count must be -1 (infinite) or a positive integer.")
