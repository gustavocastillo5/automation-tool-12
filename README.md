[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
![Python](https://img.shields.io/badge/python-3.8%2B-blue.svg)

# Automation Tool 12

`automation-tool-12` is a high-performance, lightweight Python auto-clicker designed for repetitive desktop tasks and UI testing. Built on top of native OS automation libraries, it provides precise timing control without consuming excessive system resources.

## Features

- **Variable Click Speed:** Configure custom intervals down to millisecond precision, supporting both fixed delays and randomized human-like jitter.
- **Multi-Button Support:** Map automation triggers to left, right, or middle mouse clicks, as well as custom double-click sequences.
- **Hotwire Controls:** Toggle automation instantly using global keyboard shortcuts (`F6` to start, `F7` to pause/stop) while active in any window.
- **Coordinate Locking:** Target specific screen coordinates dynamically or lock clicks to the current active cursor position.

## Installation

Ensure you have Python 3.8 or higher installed on your system. 

1. Clone the repository:
```bash
git clone https://github.com/Developer/automation-tool-12.git
cd automation-tool-12
```

2. Install the required dependencies:
```bash
pip install -r requirements.txt
```

## Usage

Run the main application script from your terminal:

```bash
python main.py
```

### Quick Start Example

To initialize the clicker programmatically with a 50-millisecond delay using the left mouse button:

```python
from clicker import AutoClicker

# Initialize with 0.05 second delay between clicks
bot = AutoClicker(delay=0.05, button="left")

# Start clicking at current mouse position
print("Starting clicker. Press Ctrl+C to exit.")
bot.start()
```

## Contributing

Contributions are welcome! Please open an issue to discuss proposed changes or bug fixes before submitting a pull request.

## License

Distributed under the MIT License. See `LICENSE` for more information.