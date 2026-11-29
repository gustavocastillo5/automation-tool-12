class AutomationError(Exception):
    """Base exception for automation-tool-12."""
    pass

class ConfigurationError(AutomationError):
    """Raised when tool configuration is invalid."""
    pass

class ClickerRuntimeError(AutomationError):
    """Raised during click sequence execution failures."""
    pass

class InputValidationError(AutomationError):
    """Raised when user input fails validation constraints."""
    pass

class InterruptSignal(AutomationError):
    """Custom signal for emergency process termination."""
    pass