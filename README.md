<<<<<<< HEAD
# IR Laptop Controller

Control your laptop shutdown using an infrared remote control, Arduino Uno, and Python.

<p align="center">
  <img src="./photo_2026-12-06_04-55-45.jpg" alt="IR Laptop Controller" width="700">
</p>

## Components
- Arduino Uno
- KY-022 IR Receiver
- IR Remote Control
- USB Cable
- Laptop

## Connections

| KY-022 | Arduino Uno |
|---|---|
| S (Signal) | D2 |
| GND (-) | GND |
| VCC (+) | 5V |

## How It Works

1. The IR receiver detects signals from the remote.
2. Arduino reads the remote button code.
3. Python receives the command through USB.
4. When button `45` is pressed, the laptop shuts down.

## Installation

Install the required Python library:

```bash
py -3.12 -m pip install pyserial
```

## Configuration

Set your Arduino COM port in `laptop_remote.py`:

```python
PORT = "COM5"
SHUTDOWN_BUTTON = "45"
```

## Run

```bash
py -3.12 laptop_remote.py
```

**Note:** The laptop must be turned on and the Python program must be running for the remote shutdown to work.

## Project Structure

```text
IR-Laptop-Controller/
│
├── arduino/
│   └── ir_receiver.ino
│
├── laptop_remote.py
├── README.md
└── video/
    └── demo.mp4
```

## Features
- Infrared remote control
- Wireless command transmission
- Instant laptop shutdown
- Arduino and Python integration

## Author
Dejla
=======
# IR-Laptop-Controller
>>>>>>> 3e4e906c332f851e1fa4a84897bde4420db50d75
