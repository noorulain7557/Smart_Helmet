"""
Bluetooth Module
----------------
Simulates the helmet's Bluetooth connectivity.

Rule: the helmet is allowed to connect to a phone ONLY if the phone's
signal frequency falls within a set of 3 allowed frequencies (or a
range built from them). If the incoming frequency is outside that
range, the connection is rejected.
"""

import random


class BluetoothModule:
    def __init__(self, allowed_frequencies):
        """
        allowed_frequencies: a list/tuple of exactly 3 frequency values (in MHz/GHz,
        whatever unit you're using consistently), e.g. [2402, 2440, 2480]

        We treat the min and max of these 3 as the acceptable connection range.
        """
        if len(allowed_frequencies) != 3:
            raise ValueError("Exactly 3 frequencies must be provided.")

        self.allowed_frequencies = sorted(allowed_frequencies)
        self.min_freq = self.allowed_frequencies[0]
        self.max_freq = self.allowed_frequencies[-1]
        self.connected = False
        self.connected_device = None

    def scan_phone_frequency(self):
        """
        Simulates detecting a phone's Bluetooth signal frequency.
        In a real helmet this would come from the Bluetooth chip's RSSI/channel data.
        Here we randomly generate one for demo purposes.
        """
        return round(random.uniform(self.min_freq - 20, self.max_freq + 20), 2)

    def connect(self, phone_name="Unknown Phone", frequency=None):
        """
        Attempts to connect to a phone. If no frequency is passed, one is
        simulated via scan_phone_frequency().
        """
        if frequency is None:
            frequency = self.scan_phone_frequency()

        print(f"[Bluetooth] Detected '{phone_name}' at frequency {frequency}")

        if self.min_freq <= frequency <= self.max_freq:
            self.connected = True
            self.connected_device = phone_name
            print(f"[Bluetooth] ✅ Connection SUCCESSFUL — within allowed range "
                  f"({self.min_freq} - {self.max_freq}).")
            return True
        else:
            self.connected = False
            self.connected_device = None
            print(f"[Bluetooth] ❌ Connection REJECTED — {frequency} is outside "
                  f"allowed range ({self.min_freq} - {self.max_freq}).")
            return False

    def disconnect(self):
        if self.connected:
            print(f"[Bluetooth] Disconnected from {self.connected_device}.")
        self.connected = False
        self.connected_device = None

    def status(self):
        if self.connected:
            return f"Connected to {self.connected_device}"
        return "Not connected"


if __name__ == "__main__":
    # Quick demo
    bt = BluetoothModule(allowed_frequencies=[2402, 2440, 2480])
    bt.connect("Ali's Phone", frequency=2450)   # inside range -> success
    bt.connect("Random Phone", frequency=2500)  # outside range -> rejected