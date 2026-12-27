class AutoClickerError(Exception):
    """Base exception for all automation-tool-12 errors."""
    pass


class ConfigError(AutoClickerError):
    """Raised when configuration validation fails."""
    pass


class ClickerExecutionError(AutoClickerError):
    """Raised during unexpected runtime failures in the clicking loop."""
    pass


class HotkeyRegistrationError(AutoClickerError):
    """Raised when a global hotkey fails to register."""
    pass


class TargetNotFoundError(AutoClickerError):
    """Raised when a designated screen target cannot be located."""
    pass
