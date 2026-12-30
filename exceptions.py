class AutoclickerError(Exception):
    """Base exception for automation-tool-12."""
    pass

class ConfigurationError(AutoclickerError):
    """Raised when settings are invalid or missing."""
    pass

class InputDeviceError(AutoclickerError):
    """Raised when the mouse or keyboard cannot be accessed."""
    pass

class ExecutionTimeoutError(AutoclickerError):
    """Raised when click operations exceed allowed duration."""
    pass

def validate_click_interval(interval: float):
    """Ensures click interval is within safe operating bounds."""
    if interval < 0.01:
        raise ConfigurationError(f"Interval {interval}s too low; may crash OS.")
    if interval > 60.0:
        raise ConfigurationError(f"Interval {interval}s too high; check settings.")

def handle_device_access(func):
    """Decorator for catching input device related errors."""
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except PermissionError as e:
            raise InputDeviceError("Insufficient privileges to control mouse.") from e
        except Exception as e:
            raise AutoclickerError(f"Unexpected automation failure: {str(e)}") from e
    return wrapper