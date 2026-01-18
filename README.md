# KEF LSX Control

Command-line tool for controlling KEF LSX first generation speakers.

## Features

- Power control (on/off/standby)
- Volume control (set, increase, decrease)
- Mute/unmute
- Input source selection (WiFi, Bluetooth, AUX, Optical, USB)
- Playback control (play/pause, next, previous)
- Status monitoring

## Requirements

- Python 3.7+
- KEF LSX first generation speakers on your network
- Network connectivity to your speakers

## Installation

1. Clone this repository:
```bash
git clone <repository-url>
cd kef
```

2. Install dependencies:
```bash
pip install aiokef

# optionally, install setuptools
pip install setuptools
```

3. Make the script executable (optional):
```bash
chmod +x kef-control.py
```

4. Optionally, add an alias
```bash
alias kef-control='/path/to/kef-control.py'
```

## Configuration

### Default Speaker IP

Edit the `DEFAULT_HOST` variable in `kef-control.py` (line 10) to match your speaker's IP address:
```python
DEFAULT_HOST = "192.168.1.186"  # Change to your speaker's IP
```

### Environment Variable

Alternatively, set the `KEF_IP` environment variable:
```bash
export KEF_IP="192.168.1.50"
```

## Usage

### Basic Commands

```bash
# Turn speakers on
./kef-control.py on

# Turn speakers off (standby)
./kef-control.py off

# Get speaker status
./kef-control.py status
```

### Volume Control

```bash
# Set volume to specific level (0-100)
./kef-control.py volume 50

# Increase volume by 10
./kef-control.py vol-up 10

# Decrease volume by 10
./kef-control.py vol-down 10

# Mute/unmute
./kef-control.py mute
./kef-control.py unmute
```

### Source Selection

```bash
# Change input source
./kef-control.py source optical
./kef-control.py source bluetooth
./kef-control.py source wifi
./kef-control.py source aux
./kef-control.py source usb
```

### Playback Control

```bash
# Toggle play/pause
./kef-control.py play

# Next track
./kef-control.py next

# Previous track
./kef-control.py prev
```

### Custom Host

Specify a different speaker IP address:
```bash
./kef-control.py --host 192.168.1.50 status
./kef-control.py -H 192.168.1.50 on
```

## Available Commands

| Command | Description |
|---------|-------------|
| `on` | Turn speakers on |
| `off` | Turn speakers off (standby) |
| `source <name>` | Change input source (wifi, bluetooth, aux, optical, usb) |
| `volume <level>` | Set volume (0-100) |
| `vol-up [amount]` | Increase volume (default: 5) |
| `vol-down [amount]` | Decrease volume (default: 5) |
| `mute` | Mute speakers |
| `unmute` | Unmute speakers |
| `play` | Toggle play/pause |
| `next` | Next track |
| `prev` | Previous track |
| `status` | Display speaker status |

## Global Options

| Option | Description |
|--------|-------------|
| `--host, -H <ip>` | Speaker IP address (default: 192.168.1.186 or KEF_IP env var) |
| `--port, -p <port>` | Speaker port (default: 50001) |

## Dependencies

- [aiokef](https://pypi.org/project/aiokef/) - Async library for controlling KEF speakers

## Troubleshooting

- Ensure your speakers are on the same network as the computer running this tool
- Verify the speaker's IP address is correct
- Check that port 50001 is accessible (default KEF control port)
- Some commands may timeout if speakers are in deep standby mode

## License

This project uses the aiokef library which is available under its own license terms.
