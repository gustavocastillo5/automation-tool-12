import time
import threading
from queue import Queue

class ClickHandler:
    """High-frequency click execution handler using thread-safe queue."""
    def __init__(self):
        self._queue = Queue(maxsize=1000)
        self._running = False
        self._thread = None

    def start(self):
        self._running = True
        self._thread = threading.Thread(target=self._process_queue, daemon=True)
        self._thread.start()

    def stop(self):
        self._running = False
        if self._thread:
            self._thread.join()

    def queue_click(self, x, y):
        """Non-blocking insertion of click coordinates."""
        try:
            self._queue.put_nowait((x, y))
        except:
            pass

    def _process_queue(self):
        """Batch processing loop to minimize context switching."""
        while self._running:
            if not self._queue.empty():
                coords = self._queue.get()
                self._perform_native_click(*coords)
            else:
                time.sleep(0.001)

    def _perform_native_click(self, x, y):
        """Mock low-level input interface."""
        # Logic would interface with win32api or xdotool here
        pass