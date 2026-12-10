class AutomationError(Exception):
    """Base exception for automation-tool-12."""
    pass

class ClickExecutionError(AutomationError):
    """Raised when mouse events fail to register."""
    pass

class CoordinateOutOfBoundsError(AutomationError):
    """Raised when click targets are off-screen."""
    pass

class PerformanceThresholdExceeded(AutomationError):
    """Raised when system latency exceeds safe bounds."""
    pass

def validate_system_readiness(cpu_usage: float, ram_usage: float) -> None:
    """Enforce performance constraints during execution."""
    MAX_CPU = 85.0
    MAX_RAM = 90.0
    
    if cpu_usage > MAX_CPU or ram_usage > MAX_RAM:
        raise PerformanceThresholdExceeded(
            f"System load too high: CPU {cpu_usage}%, RAM {ram_usage}%"
        )

def handle_execution_fault(error: Exception) -> None:
    """Centralized error reporting for core operations."""
    if isinstance(error, (ClickExecutionError, CoordinateOutOfBoundsError)):
        print(f"[CRITICAL] Automation failure: {error}")
    elif isinstance(error, PerformanceThresholdExceeded):
        print(f"[WARNING] Throttling core operations: {error}")
    else:
        print(f"[ERROR] Unexpected system state: {error}")