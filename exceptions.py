class AutoclickerError(Exception):
    """Base exception for automation-tool-12."""
    pass

class InvalidConfigurationError(AutoclickerError):
    """Raised when configuration values are out of bounds."""
    def __init__(self, key: str, value: any, message: str = "Invalid configuration value"):
        self.key = key
        self.value = value
        super().__init__(f"{message}: '{key}' = {value}")

class TargetNotFoundError(AutoclickerError):
    """Raised when a visual click target cannot be located."""
    def __init__(self, target_name: str):
        self.target_name = target_name
        super().__init__(f"Specified click target not found on screen: '{target_name}'")

class ClickRateLimitError(AutoclickerError):
    """Raised when CPS exceeds safety limits."""
    def __init__(self, current_cps: float, max_cps: float):
        self.current_cps = current_cps
        self.max_cps = max_cps
        super().__init__(f"CPS limit exceeded: {current_cps} (Max allowed: {max_cps})")

class SafetyBoundaryError(AutoclickerError):
    """Raised when click coordinates fall outside safe display bounds."""
    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y
        super().__init__(f"Coordinates ({x}, {y}) violate safety boundaries")

def handle_autoclicker_exception(exc: AutoclickerError) -> str:
    """Format exception for logging and safe UI display."""
    return f"[CRITICAL ERROR] {type(exc).__name__}: {str(exc)}"
