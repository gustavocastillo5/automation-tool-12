import time
import threading
from typing import Optional

class AutoClickerCore:
    def __init__(self, interval: float = 0.1, button: str = 'left') -> None:
        self.interval = interval
        self.button = button
        self._running = False
        self._thread: Optional[threading.Thread] = None

    def _click_loop(self) -> None:
        while self._running:
            # Simulated click action
            time.sleep(self.interval)

    def start_clicking(self) -> None:
        if not self._running:
            self._running = True
            self._thread = threading.Thread(target=self._click_loop, daemon=True)
            self._thread.start()

    def stop_clicking(self) -> None:
        if self._running:
            self._running = False
            if self._thread:
                self._thread.join(timeout=1.0)
                self._thread = None

    def update_settings(self, interval: Optional[float] = None, button: Optional[str] = None) -> None:
        if interval is not None:
            self.interval = max(0.01, interval)
        if button is not None:
            self.button = button
