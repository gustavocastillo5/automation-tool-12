class AutoclickerError(Exception):
    """Base exception for automation-tool-12."""
    pass

class ConfigError(AutoclickerError):
    """Raised when configuration values are invalid or missing."""
    def __init__(self, key: str, value: any, reason: str):
        self.key = key
        self.value = value
        self.reason = reason
        message = f"Invalid configuration for '{key}' (value: {value}): {reason}"
        super().__init__(message)

class ClickerExecutionError(AutoclickerError):
    """Raised when the autoclicker fails to execute an action."""
    def __init__(self, action: str, details: str):
        self.action = action
        self.details = details
        message = f"Failed to execute clicker action '{action}': {details}"
        super().__init__(message)

class CoordinateOutOfBoundsError(AutoclickerError):
    """Raised when target coordinates are outside screen boundaries."""
    def __init__(self, x: int, y: int, max_x: int, max_y: int):
        self.x = x
        self.y = y
        message = f"Coordinates ({x}, {y}) exceed screen limits ({max_x}, {max_y})."
        super().__init__(message)

class RateLimitExceededError(AutoclickerError):
    """Raised when CPS (clicks per second) exceeds safety limits."""
    def __init__(self, current_cps: float, max_cps: float):
        self.current_cps = current_cps
        self.max_cps = max_cps
        message = f"Requested CPS ({current_cps}) exceeds safety maximum ({max_cps})."
        super().__init__(message)
