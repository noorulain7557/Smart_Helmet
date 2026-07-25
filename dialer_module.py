"""
Dialer Module
-------------
This is the "already made" module the sensor imports. It's responsible for
opening the phone dialer, calling the emergency number, and transmitting the
rider's location.

In a real system this would talk to the phone's telephony API (e.g. via
Android Intents/Bluetooth HFP) and a GPS module. Here everything is
simulated with print statements so the whole project runs standalone.
"""

import random


class Dialer:
    def __init__(self, emergency_number="1122"):
        self.emergency_number = emergency_number
        self.call_log = []

    def get_current_location(self):
        """
        Simulates fetching GPS coordinates.
        Replace this with a real GPS/location API call on actual hardware.
        """
        # Random-ish coordinates near Rawalpindi/Islamabad for demo purposes
        latitude = round(33.6 + random.uniform(-0.05, 0.05), 6)
        longitude = round(73.0 + random.uniform(-0.05, 0.05), 6)
        return latitude, longitude

    def open_dialer(self):
        print(f"[Dialer] 📞 Opening phone dialer...")

    def call_emergency(self, reason="Accident detected"):
        """
        Opens the dialer, calls the emergency number, and sends location.
        """
        self.open_dialer()
        lat, lon = self.get_current_location()

        print(f"[Dialer] Dialing {self.emergency_number} — Reason: {reason}")
        print(f"[Dialer] 📍 Sending location: latitude={lat}, longitude={lon}")
        print(f"[Dialer] ☎️  Connected to {self.emergency_number}. Help is on the way.")

        record = {
            "number": self.emergency_number,
            "reason": reason,
            "latitude": lat,
            "longitude": lon,
        }
        self.call_log.append(record)
        return record


if __name__ == "__main__":
    d = Dialer()
    d.call_emergency("Test call")