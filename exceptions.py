class AutoclickerError(Exception):
    """Base exception for all automation-tool-12 errors."""
    pass

class ConfigurationError(AutoclickerError):
    """Raised when the clicker configuration is invalid."""
    pass

class DeviceNotFoundError(AutoclickerError):
    """Raised when hardware or screen mapping fails."""
    pass

class ExecutionError(AutoclickerError):
    """Raised during active click sequence failures."""
    pass

def validate_click_coords(x: int, y: int) -> None:
    """Ensures screen coordinates are within valid bounds."""
    if x < 0 or y < 0:
        raise ConfigurationError(f"Invalid coordinates: ({x}, {y})")

def handle_execution_fault(error: Exception) -> None:
    """Centralized reporting for automation sequence interruptions."""
    if isinstance(error, AutoclickerError):
        print(f"[Automation Error]: {error}")
    else:
        print(f"[Unexpected Fault]: {type(error).__name__} - {error}")