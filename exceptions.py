class AutoclickerError(Exception):
    """Base exception for all autoclicker tool errors."""
    pass

class ClickRateLimitError(AutoclickerError):
    """Raised when the click frequency exceeds safety thresholds."""
    def __init__(self, rate: float, max_rate: float):
        self.rate = rate
        self.max_rate = max_rate
        super().__init__(f"Click rate {rate} Hz exceeds maximum allowed {max_rate} Hz")

class HotkeyRegistrationError(AutoclickerError):
    """Raised when a global hotkey fails to bind."""
    def __init__(self, key: str, reason: str):
        self.key = key
        self.reason = reason
        super().__init__(f"Failed to register hotkey '{key}': {reason}")

class StateTransitionError(AutoclickerError):
    """Raised when an invalid state change is attempted."""
    def __init__(self, current_state: str, target_state: str):
        self.current_state = current_state
        self.target_state = target_state
        super().__init__(f"Invalid state transition from '{current_state}' to '{target_state}'")

class TargetNotFoundError(AutoclickerError):
    """Raised when a visual click target cannot be located on screen."""
    def __init__(self, target_name: str):
        self.target_name = target_name
        super().__init__(f"Visual target '{target_name}' not found on display")
