from typing import Optional

class AutomationError(Exception):
    """Base exception for all automation-tool-12 errors."""
    def __init__(self, message: str, code: Optional[int] = None) -> None:
        super().__init__(message)
        self.code = code

class ClickerRuntimeError(AutomationError):
    """Raised when the autoclicker execution fails."""
    pass

class ConfigurationError(AutomationError):
    """Raised when provided settings are invalid."""
    pass

class DeviceNotFoundError(AutomationError):
    """Raised when the target coordinate or process is missing."""
    pass

class ExecutionTimeoutError(AutomationError):
    """Raised when an operation exceeds allocated time."""
    def __init__(self, message: str, timeout: float) -> None:
        super().__init__(message)
        self.timeout = timeout

def raise_error(message: str, error_type: type = AutomationError) -> None:
    """Utility to raise custom exceptions with standard messaging."""
    raise error_type(message)