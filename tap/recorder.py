class TapRecorder:

    def __init__(self):
        self.taps = []

    def clear(self):
        self.taps.clear()

    def add_tap(self, time_ms):
        self.taps.append(time_ms)

    def get_taps(self):
        return self.taps