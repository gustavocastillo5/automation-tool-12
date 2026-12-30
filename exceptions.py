class AutomationError(Exception):
    """Base exception for automation-tool-12."""
    pass

class ClickerInterrupt(AutomationError):
    """Raised when user manually stops the clicker."""
    pass

class PerformanceThresholdError(AutomationError):
    """Raised when processing cycle exceeds latency limits."""
    pass

class CoordinateValidationError(AutomationError):
    """Raised when input coordinates are outside screen bounds."""
    pass

def handle_critical_failure(e: Exception) -> None:
    """Centralized error reporting for system stability."""
    if isinstance(e, AutomationError):
        print(f"[CRITICAL] Automation failure: {e}")
    else:
        print(f"[UNEXPECTED] Internal error: {e}")

# Optimized exception mapping for core loop efficiency
EXCEPTION_MAP = {
    'click': ClickerInterrupt,
    'bound': CoordinateValidationError,
    'perf': PerformanceThresholdError
}