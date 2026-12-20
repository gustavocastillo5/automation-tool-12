import sys
import ctypes

# Performance constants for click engine
DEFAULT_CLICK_INTERVAL = 0.01  # Minimum delay in seconds
MAX_THREAD_COUNT = 8          # Thread pool limit

# OS-specific optimizations
IS_WINDOWS = sys.platform == "win32"

if IS_WINDOWS:
    # Increase process priority to reduce input latency
    PROCESS_MODE_BACKGROUND_BEGIN = 0x00010000
    KERNEL32 = ctypes.windll.kernel32
    
    def set_high_performance_mode():
        """Boosts process priority for millisecond precision"""
        pid = KERNEL32.GetCurrentProcess()
        # Set priority class to ABOVE_NORMAL_PRIORITY_CLASS (0x8000)
        KERNEL32.SetPriorityClass(pid, 0x8000)

# Event buffer settings
BUFFER_SIZE = 1024
QUEUE_TIMEOUT = 0.005