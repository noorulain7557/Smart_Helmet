"""
Sensor Module
-------------
Simulates the helmet's crash/shock sensor.

Rule: the sensor monitors an RPM/shock value. If that value crosses a
danger threshold (meaning a sudden impact/crash), it triggers the
Dialer module, which opens the phone dialer, calls the emergency
number 1122, and sends the current location.
"""

import random
from dialer_module import Dialer


class ShockSensor:
    def __init__(self, rpm_shock_threshold=800, emergency_number="1122"):
        """
        rpm_shock_threshold: the RPM/shock unit value above which a crash
                              is assumed to have occurred.
        """
        self.rpm_shock_threshold = rpm_shock_threshold
        self.dialer = Dialer(emergency_number=emergency_number)
        self.last_reading = None

    def read_rpm_shock(self):
        """
        Simulates a sensor reading. In real hardware this would come from
        an accelerometer/gyroscope module (e.g. MPU6050) measuring sudden
        deceleration or rotational shock.
        """
        # Normally low values, occasionally spikes to simulate a crash
        if random.random() < 0.2:  # 20% chance of a "crash spike" for demo
            reading = random.randint(850, 1200)
        else:
            reading = random.randint(50, 400)

        self.last_reading = reading
        return reading

    def check(self, reading=None):
        """
        Checks a sensor reading against the threshold. If it exceeds the
        threshold, triggers the dialer to call emergency services.
        """
        if reading is None:
            reading = self.read_rpm_shock()

        print(f"[Sensor] RPM/Shock reading: {reading} (threshold: {self.rpm_shock_threshold})")

        if reading >= self.rpm_shock_threshold:
            print("[Sensor] ⚠️  Impact detected! Triggering emergency dialer...")
            self.dialer.call_emergency(reason=f"Crash detected (shock value {reading})")
            return True
        else:
            print("[Sensor] Normal — no impact detected.")
            return False


if __name__ == "__main__":
    sensor = ShockSensor(rpm_shock_threshold=800)
    for _ in range(5):
        sensor.check()
        print("-" * 40)