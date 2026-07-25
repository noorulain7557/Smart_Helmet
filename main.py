"""
Smart Helmet — Main Controller
-------------------------------
Ties together all four features:
  1. Bluetooth phone connectivity (frequency-range restricted)
  2. Sensor (RPM/shock -> dialer -> emergency call + location)
  3. Night vision (scheduled green light)
  4. Continuous monitoring loop

Run this file to see a full simulated demo of the helmet in action.
"""

import time
from bluetooth_module import BluetoothModule
from sensor_module import ShockSensor
from night_vision import NightVision


class SmartHelmet:
    def __init__(self, allowed_frequencies, night_vision_time, rpm_shock_threshold=800):
        self.bluetooth = BluetoothModule(allowed_frequencies)
        self.sensor = ShockSensor(rpm_shock_threshold=rpm_shock_threshold)
        self.night_vision = NightVision(target_time=night_vision_time)

    def power_on(self, phone_name="Rider's Phone", phone_frequency=None):
        print("=" * 50)
        print("🪖  SMART HELMET BOOTING UP")
        print("=" * 50)

        # 1. Try Bluetooth connection to phone
        self.bluetooth.connect(phone_name, frequency=phone_frequency)
        print()

        # 2. Check night vision light against current time
        self.night_vision.check_and_update()
        print()

        # 3. Take a sensor reading
        self.sensor.check()
        print()

        print("=" * 50)
        print("Helmet status:")
        print(f"  Bluetooth   : {self.bluetooth.status()}")
        print(f"  Night Vision: {self.night_vision.status()}")
        print("=" * 50)

    def monitor(self, cycles=5, delay=1):
        """
        Continuously checks the sensor and night vision light,
        simulating the helmet running while the rider is on the road.
        """
        print("\n🔄 Starting live monitoring loop...\n")
        for i in range(1, cycles + 1):
            print(f"--- Cycle {i} ---")
            self.night_vision.check_and_update()
            crashed = self.sensor.check()
            if crashed:
                print("🚨 Emergency handled. Stopping monitoring loop.")
                break
            time.sleep(delay)
            print()


if __name__ == "__main__":
    # ---- Configuration (edit these to match your project requirements) ----
    ALLOWED_FREQUENCIES = [2402, 2440, 2480]   # the 3 Bluetooth frequencies
    NIGHT_VISION_TIME = "17:00:00"             # 5:00:00 PM -> light turns on
    RPM_SHOCK_THRESHOLD = 800                  # crash detection threshold

    helmet = SmartHelmet(
        allowed_frequencies=ALLOWED_FREQUENCIES,
        night_vision_time=NIGHT_VISION_TIME,
        rpm_shock_threshold=RPM_SHOCK_THRESHOLD,
    )

    # Try connecting with a frequency INSIDE the allowed range
    helmet.power_on(phone_name="Rider's Phone", phone_frequency=2450)

    # Run a short live monitoring demo
    helmet.monitor(cycles=5, delay=1)