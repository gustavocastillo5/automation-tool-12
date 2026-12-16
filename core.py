import time
import threading
from pynput.mouse import Button, Controller

class ClickEngine:
    """High-performance clicking engine for automation-tool-12."""

    def __init__(self, interval=0.1, button='left'):
        self.mouse = Controller()
        self.interval = interval
        self.button = Button.left if button == 'left' else Button.right
        self.active = False
        self._thread = None

    def _run_loop(self):
        """Core loop optimized with high-resolution performance counter."""
        # Use perf_counter for microsecond precision
        next_time = time.perf_counter()

        while self.active:
            current_time = time.perf_counter()
            if current_time >= next_time:
                self.mouse.click(self.button)
                # Add interval to previous target to avoid cumulative drift
                next_time += self.interval

            # Optimization: balance CPU usage with execution accuracy
            # Calculate wait duration to target the next execution window
            wait = next_time - time.perf_counter()
            if wait > 0.001:
                # Sleep shorter than necessary to account for OS scheduler overhead
                time.sleep(wait * 0.7)

    def start(self):
        """Starts the clicking process in a background thread."""
        if not self.active:
            self.active = True
            self._thread = threading.Thread(target=self._run_loop, daemon=True)
            self._thread.start()

    def stop(self):
        """Gracefully stops the engine and joins the background thread."""
        self.active = False
        if self._thread and self._thread.is_alive():
            self._thread.join()

    def update_interval(self, new_interval):
        """Thread-safe update of the clicking frequency."""
        self.interval = max(0.001, new_interval)