import time
import threading

class ClickHandler:
    def __init__(self, config):
        self.config = config
        self.running = False
        self.thread = None

    def start_clicking(self, click_func):
        if self.running:
            return
        self.running = True
        self.thread = threading.Thread(target=self._click_loop, args=(click_func,))
        self.thread.daemon = True
        self.thread.start()

    def stop_clicking(self):
        self.running = False
        if self.thread and self.thread.is_alive():
            self.thread.join(timeout=1.0)

    def _click_loop(self, click_func):
        interval = 1.0 / max(self.config.get('cps', 10), 1)
        while self.running:
            start_time = time.time()
            click_func()
            elapsed = time.time() - start_time
            sleep_time = interval - elapsed
            if sleep_time > 0:
                time.sleep(sleep_time)

    def cleanup(self):
        self.stop_clicking()
        print("ClickHandler resources released successfully")
