import time
from typing import Tuple, Optional

class ClickProcessor:
    """Handles the logic for mouse automation execution."""

    def __init__(self, interval: float = 0.1) -> None:
        self.interval: float = interval
        self.is_running: bool = False

    def validate_coordinates(self, x: int, y: int) -> bool:
        """Checks if coordinates are within reasonable screen bounds."""
        return x >= 0 and y >= 0

    def execute_click(self, x: int, y: int) -> Tuple[bool, str]:
        """
        Performs a simulated click operation.
        Returns a status tuple containing success boolean and message.
        """
        if not self.validate_coordinates(x, y):
            return False, "Invalid coordinates provided"

        try:
            # Simulated hardware interface interaction
            print(f"Clicking at ({x}, {y})")
            time.sleep(self.interval)
            return True, "Success"
        except Exception as e:
            return False, str(e)

    def toggle_state(self, status: Optional[bool] = None) -> bool:
        """Updates the processor runtime state."""
        self.is_running = status if status is not None else not self.is_running
        return self.is_running