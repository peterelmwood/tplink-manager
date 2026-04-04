# TP-Link Manager

A tool for managing and controlling TP-Link smart devices programmatically.

## Features

- Discover TP-Link devices on your network
- Control smart plugs, bulbs, and switches
- Monitor device status and energy consumption
- Batch device operations
- Command-line interface and Python API

## Installation

```bash
uv sync
```

## Quick Start

```python
from tplink_manager import Manager

manager = Manager()
devices = manager.discover()

for device in devices:
    print(f"{device.name}: {device.status}")
```

## CLI Usage

```bash
tplink-manager discover
tplink-manager control --device <ip> --action on
```

## Requirements

- Python 3.7+
- Network access to TP-Link devices

## License

MIT

## Contributing

Contributions welcome. Please open an issue or submit a pull request.