
"""
rhythm_analyzer.py

Analyseert ritmische informatie op basis van geregistreerde taps.
"""

from statistics import median


class RhythmAnalyzer:
    """Voert ritme-analyses uit op een lijst met taps."""

    def calculate_bpm(self, taps):
        """
        Bereken het tempo (BPM) op basis van de mediaan van de intervallen
        tussen opeenvolgende taps.

        Parameters
        ----------
        taps : list[int]
            Lijst met tap-tijdstippen in milliseconden.

        Returns
        -------
        float
            BPM, of 0 wanneer er te weinig taps zijn.
        """

        if len(taps) < 2:
            return 0.0

        intervals = [
            taps[i] - taps[i - 1]
            for i in range(1, len(taps))
        ]

        # Verwijder ongeldige intervallen
        intervals = [i for i in intervals if i > 0]

        if not intervals:
            return 0.0

        interval = median(intervals)

        return 60000 / interval

    def get_intervals(self, taps):
        """
        Geef alle intervallen tussen opeenvolgende taps terug.
        """

        if len(taps) < 2:
            return []

        return [
            taps[i] - taps[i - 1]
            for i in range(1, len(taps))
        ]