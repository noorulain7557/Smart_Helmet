Smart Helmet (Python Simulation)

A simulated smart helmet system with four features: Bluetooth connectivity,
sensor-based crash detection, a dialer module, and night vision.

Files
- `bluetooth_module.py` — connects to a phone only if its frequency falls within 3 allowed values (min–max range)
- `night_vision.py` — turns on a green light automatically at a scheduled time (uses `time`)
- `dialer_module.py` — the pre-made "dialer" that calls 1122 and sends GPS location
- `sensor_module.py` — reads an RPM/shock value; if it crosses a threshold, it triggers the dialer
- `main.py` — runs everything together in one demo

How to run

python3 main.py


How to customize
Open `main.py` and edit these three lines:
Python
ALLOWED_FREQUENCIES = [2402, 2440, 2480]   # your 3 Bluetooth frequencies
NIGHT_VISION_TIME = "17:00:00"             # 24-hour format, e.g. 5:00 PM
RPM_SHOCK_THRESHOLD = 800                  # sensitivity of crash detection
