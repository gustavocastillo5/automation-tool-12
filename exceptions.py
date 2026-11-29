from typing import Optional

class AutomationError(Exception):
    """Base exception for automation-tool-12 errors."""
    def __init__(self, message: str, code: Optional[int] = None) -> None:
        self.code = code
        super().__init__(f"[{code}] {message}" if code else message)

class ClickerConfigurationError(AutomationError):
    """Raised when configuration values are invalid."""
    pass

class CoordinateOutOfBoundsError(AutomationError):
    """Raised when requested coordinates are outside screen bounds."""
    def __init__(self, x: int, y: int) -> None:
        super().__init__(f"Coordinates ({x}, {y}) are invalid.", 400)

class ProcessExecutionError(AutomationError):
    """Raised when the automation engine fails to execute a click."""
    def __init__(self, target_pid: int, reason: str) -> None:
        super().__init__(f"Failed to interact with PID {target_pid}: {reason}", 500)

class InterruptSignal(AutomationError):
    """Raised when a manual interrupt signal is received."""
    def __init__(self) -> None:
        super().__init__("Automation process interrupted by user.", 130)