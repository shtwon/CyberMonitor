# CachyHUD - Cyberpunk System Monitor

CachyHUD is a terminal-based system monitor (TUI) with a "Cyberpunk 2077" aesthetic, built with Python and Textual.

![Cyberpunk Theme](https://img.shields.io/badge/Style-Cyberpunk-bc13fe)

## Features
- **CPU Core Metrics**: Visual bars for individual core usage.
- **Memory Matrix**: Real-time RAM usage and digital clock.
- **Neural Network Processor (GPU)**: NVIDIA GPU temperature and VRAM monitoring (with graceful fallback).
- **System Log**: A scrolling log window simulating kernel/cybernetic messages.
- **Rich Aesthetics**: Neon Purple (#BC13FE) and Acid Green (#39FF14) color scheme.

## Installation

1. Clone the repository:
   ```bash
   git clone git@github.com:shtwon/CyberMonitor.git
   cd CyberMonitor
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Run the application:
```bash
python main.py
```

Press `q` to exit the application.

## Requirements
- Python 3.11+
- `textual`
- `psutil`
- `gputil` (Optional, for GPU stats)

## License
MIT
