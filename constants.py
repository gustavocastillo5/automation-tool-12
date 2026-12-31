# Performance optimization constants for automation-tool-12 (autoclicker)

# Minimum delay between clicks in milliseconds to prevent CPU throttling
MIN_CLICK_INTERVAL_MS = 1

# Default click interval for standard autoclicker speed (in seconds)
DEFAULT_CLICK_INTERVAL = 0.01

# High-precision sleep threshold using busy-waiting (in seconds)
# OS sleep is inaccurate below 10ms, use spinlock for sub-millisecond precision
BUSY_WAIT_THRESHOLD = 0.015

# Maximum clicks per second safety limit to avoid system freezing
MAX_CLICKS_PER_SECOND = 1000

# Buffer size for pre-compiled win32 API point structures
COORD_CACHE_SIZE = 256

# Thread priority boost flags for real-time execution
THREAD_PRIORITY_HIGHEST = 2

# Batch size for event queue processing
EVENT_BATCH_SIZE = 64

# Memory pooling chunk size for click coordinate allocations
MEMORY_POOL_CHUNK_SIZE = 512
