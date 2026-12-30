# automation-tool-12

`automation-tool-12` is a high-performance, Python-based autoclicker designed for task automation and repetitive UI testing. It utilizes native system hooks to deliver precise, low-latency click events across multiple platforms.

### Features
* **Multi-Button Support:** Configure automated clicks for Left, Right, and Middle mouse buttons with custom intervals.
* **Smart Anti-Detection:** Randomizes click timing by configurable millisecond offsets to mimic human interaction patterns.
* **Global Hotkey Control:** Start, stop, and pause sequences instantly using global keyboard shortcuts.
* **Coordinate-Based Precision:** Supports both dynamic "follow-cursor" mode and static coordinate anchoring for consistent target clicking.

### Installation

Ensure you have [Python 3.8+](https://www.python.org/) installed, then clone the repository and install dependencies:

```bash
git clone https://github.com/Developer/automation-tool-12.git
cd automation-tool-12
pip install -r requirements.txt
```

### Usage

Run the tool from your terminal. Use the `--help` flag to view all configurable parameters including delay, click counts, and button types.

**Basic execution example:**
To trigger 100 left-clicks with a 50ms interval between each:

```bash
python main.py --button left --interval 0.05 --count 100
```

To run the tool in continuous mode (infinite loop):

```bash
python main.py --continuous --interval 1.5
```

*Note: Administrative/Sudo privileges may be required on some Linux distributions to allow the script to hook into system input devices.*

### License

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.