import time
import threading
from typing import Callable, Optional

class FastClickerEngine:
    def __init__(self, interval_ms: int = 10) -> None:
        self.interval = interval_ms / 1000.0
        self._running = False
        self._thread: Optional[threading.Thread] = None
        self._lock = threading.Lock()

    def set_interval(self, interval_ms: int) -> None:
        with self._lock:
            self.interval = interval_ms / 1000.0

    def start_clicking(self, click_action: Callable[[], None]) -> None:
        with self._lock:
            if self._running:
                return
            self._running = True
        
        self._thread = threading.Thread(target=self._click_loop, args=(click_action,), daemon=True)
        self._thread.start()

    def stop_clicking(self) -> None:
        with self._lock:
            self._running = False
        
        if self._thread and self._thread.is_alive():
            self._thread.join(timeout=1.0)
            self._thread = None

    def _click_loop(self, click_action: Callable[[], None]) -> None:
        next_time = time.perf_counter()
        while True:
            with self._lock:
                if not self._running:
                    break
                current_interval = self.interval

            click_action()
            
            next_time += current_interval
            sleep_duration = next_time - time.perf_counter()
            
            if sleep_duration > 0:
                time.sleep(sleep_duration)
            else:
                next_time = time.perf_counter()
