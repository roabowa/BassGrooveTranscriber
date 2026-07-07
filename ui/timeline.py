from PySide6.QtWidgets import QWidget
from PySide6.QtGui import QPainter, QColor, QPen
from PySide6.QtCore import Qt


class TimelineWidget(QWidget):

    def __init__(self):
        super().__init__()

        self.taps = []
        self.position = 0
        self.duration = 1
        self.bpm = 120

    def setTaps(self, taps):
        self.taps = taps
        self.update()

    def setPosition(self, position_ms):
        self.position = position_ms
        self.update()

    def setDuration(self, duration_ms):
        self.duration = max(duration_ms, 1)

    def paintEvent(self, event):

        painter = QPainter(self)
        play_x = int((self.position / self.duration) * self.width())
        # achtergrond
        painter.fillRect(self.rect(), QColor(20, 20, 20))

        w = self.width()
        h = self.height()

        # baseline
        pen = QPen(QColor(255, 60, 60))
        pen.setWidth(2)
        painter.setPen(pen)

        y = h // 2
        painter.drawLine(play_x, 0, play_x, self.height())

        # taps tekenen
        tap_pen = QPen(QColor(255, 255, 255))
        tap_pen.setWidth(3)
        painter.setPen(tap_pen)

        for t in self.taps:
            x = int((t / self.duration) * w)
            painter.drawLine(x, y - 20, x, y + 20)

        # playhead (rode lijn)
        play_x = int((self.position / self.duration) * w)

        play_pen = QPen(QColor(255, 60, 60))
        play_pen.setWidth(2)
        painter.setPen(play_pen)

        painter.drawLine(play_x, 0, play_x, h)
        beat_interval_ms = 60000 / self.bpm

        for t in range(0, int(self.duration), int(beat_interval_ms)):
            x = int((t / self.duration) * self.width())
            painter.drawLine(x, 0, x, self.height())