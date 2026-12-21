import time
import random

def calculate_delay(base_ms: int, variance_ms: int) -> float:
    """Calculate a randomized delay to simulate human-like autoclicking."""
    variance = random.randint(-variance_ms, variance_ms)
    final_delay = max(0.0, (base_ms + variance) / 1000.0)
    return final_delay

def human_sleep(base_ms: int, variance_ms: int = 15) -> None:
    """Sleep for a randomized duration to avoid detection."""
    delay = calculate_delay(base_ms, variance_ms)
    time.sleep(delay)

def clamp_coordinates(x: int, y: int, screen_width: int, screen_height: int) -> tuple[int, int]:
    """Ensure click coordinates stay within screen boundaries."""
    clamped_x = max(0, min(x, screen_width - 1))
    clamped_y = max(0, min(y, screen_height - 1))
    return clamped_x, clamped_y

def format_elapsed_time(seconds: float) -> str:
    """Format session duration into a readable string."""
    mins, secs = divmod(int(seconds), 60)
    hours, mins = divmod(mins, 60)
    if hours > 0:
        return f"{hours:02d}:{mins:02d}:{secs:02d}"
    return f"{mins:02d}:{secs:02d}"
