def calculate_bpm(self):
        taps = self.recorder.get_taps()

        print("Taps:", taps)

        if len(taps) < 2:
            return 0

        intervals = []

        for i in range(1, len(taps)):
            diff = taps[i] - taps[i - 1]
            intervals.append(diff)

        print("Intervals:", intervals)

        avg_interval = sum(intervals) / len(intervals)
        bpm = 60000 / avg_interval

        print("Average interval:", avg_interval)
        print("BPM:", bpm)

        return bpm