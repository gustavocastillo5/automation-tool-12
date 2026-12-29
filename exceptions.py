from typing import Optional

class AutomationError(Exception):
    """Base exception class for automation-tool-12."""
    def __init__(self, message: str, code: Optional[int] = None) -> None:
        self.message: str = message
        self.code: Optional[int] = code
        super().__init__(self.message)

class ClickerConfigurationError(AutomationError):
    """Raised when the autoclicker configuration is invalid."""
    pass

class InputDeviceError(AutomationError):
    """Raised when peripheral access fails or is blocked."""
    pass

class ExecutionTimeoutError(AutomationError):
    """Raised when an automation sequence exceeds defined limits."""
    pass

class TargetNotFoundError(AutomationError):
    """Raised when the UI target element is not detected."""
    def __init__(self, target_name: str) -> None:
        super().__init__(f"Target element '{target_name}' could not be located.", 404)

class InterruptSignalError(AutomationError):
    """Raised when the process is terminated by the user."""
    pass