"""
Night Vision Module
--------------------
Simulates a green night-vision light on the helmet's visor/screen.

Rule: you set a target time (e.g. 5:00:00 PM / 17:00:00). Once the
system clock reaches or passes that time, the green light turns ON
automatically. Before that time, it stays OFF.

Uses the built-in 'time' library as requested.
"""

import time


class NightVision:
    def __init__(self, target_time="17:00:00", time_format="%H:%M:%S"):
        """
        target_time: the time of day the light should switch on, as a string.
                     Default format is 24-hour "HH:MM:SS", e.g. "17:00:00" = 5:00:00 PM
        time_format: the strptime/strftime format matching target_time
        """
        self.target_time_str = target_time
        self.time_format = time_format
        self.light_on = False

    def _current_time_str(self):
        return time.strftime(self.time_format)

    def check_and_update(self):
        """
        Compares current time to target_time. Turns the light on if
        current time >= target time (and keeps it on afterwards, since
        it's now 'night'). Returns the light's current state.
        """
        current = self._current_time_str()

        if current >= self.target_time_str:
            if not self.light_on:
                print(f"[Night Vision] Time is {current} — target {self.target_time_str} reached. "
                      f"🟢 Green light ON.")
            self.light_on = True
        else:
            self.light_on = False
            print(f"[Night Vision] Time is {current} — not yet {self.target_time_str}. Light OFF.")

        return self.light_on

    def force_on(self):
        """Manual override to switch the light on (e.g. rider enters a tunnel)."""
        self.light_on = True
        print("[Night Vision] Manually switched 🟢 ON.")

    def force_off(self):
        self.light_on = False
        print("[Night Vision] Manually switched OFF.")

    def status(self):
        return "ON 🟢" if self.light_on else "OFF"


if __name__ == "__main__":
    # Quick demo: set target time a few seconds in the future so you can see it flip on
    future = time.strftime("%H:%M:%S", time.localtime(time.time() + 3))
    nv = NightVision(target_time=future)
    print(f"Target time set to {future} (3 seconds from now)")

    for _ in range(5):
        nv.check_and_update()
        time.sleep(1)