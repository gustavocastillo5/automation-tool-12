# automation-tool-12

`automation-tool-12` is a high-performance Python-based autoclicker designed for task automation and repetitive interface interaction. It leverages low-level system hooks to provide reliable, multi-threaded input simulation with minimal resource consumption.

![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)

### Features
*   **Precision Timing:** Supports millisecond-level delay intervals to mimic organic user behavior or execute high-speed tasks.
*   **Multi-Button Support:** Configure automated sequences for Left, Right, and Middle mouse buttons independently.
*   **Configurable Hotkeys:** Start and stop automation instantly using global keyboard shortcuts, regardless of which window is in focus.
*   **Coordinate Locking:** Optional feature to restrict clicks to specific screen coordinates or dynamic UI elements.

### Installation

Requires Python 3.8+ and `pip`.

1. Clone the repository:
   ```bash
   git clone https://github.com/Developer/automation-tool-12.git
   cd automation-tool-12
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Basic Usage

Run the tool via the command line to start the controller:

```bash
python main.py --interval 0.5 --button left
```

**Configuration Options:**
* `--interval <seconds>`: Set the time between clicks (default: 0.1).
* `--button <type>`: Choose between `left`, `right`, or `middle`.
* `--toggle <key>`: Define the global hotkey to enable/disable the clicker (default: `f6`).

To exit the application, press `Ctrl+C` in your terminal or use the defined stop hotkey.

### License
Distributed under the MIT License. See `LICENSE` for more information.