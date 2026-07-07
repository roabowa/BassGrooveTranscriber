from PySide6.QtCore import Qt, QTimer
from PySide6.QtWidgets import (
    QWidget,
    QPushButton,
    QLabel,
    QFileDialog,
    QVBoxLayout,
)

from audio.player import AudioPlayer
from tap.recorder import TapRecorder
from tap.rhythm_analyzer import RhythmAnalyzer
from ui.timeline import TimelineWidget


class MainWindow(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Bass Groove Transcriber")
        self.resize(700, 450)

        self.setFocusPolicy(Qt.StrongFocus)
        self.setFocus()

        # Core components
        self.player = AudioPlayer()
        self.recorder = TapRecorder()
        self.analyzer = RhythmAnalyzer()

        # Timer voor UI-updates
        self.timer = QTimer()
        self.timer.setInterval(30)
        self.timer.timeout.connect(self.update_ui)

        # Widgets
        self.info_label = QLabel("Geen bestand geladen")
        self.bpm_label = QLabel("BPM: --")

        self.timeline = TimelineWidget()
        self.timeline.setDuration(1)

        self.btn_open = QPushButton("Open")
        self.btn_play = QPushButton("Play")
        self.btn_pause = QPushButton("Pause")
        self.btn_stop = QPushButton("Stop")

        # Layout
        layout = QVBoxLayout()

        layout.addWidget(self.info_label)
        layout.addWidget(self.bpm_label)
        layout.addWidget(self.timeline)

        layout.addWidget(self.btn_open)
        layout.addWidget(self.btn_play)
        layout.addWidget(self.btn_pause)
        layout.addWidget(self.btn_stop)

        self.setLayout(layout)

        # Signals
        self.btn_open.clicked.connect(self.open_file)
        self.btn_play.clicked.connect(self.play)
        self.btn_pause.clicked.connect(self.player.pause)
        self.btn_stop.clicked.connect(self.stop)

    def open_file(self):
        filename, _ = QFileDialog.getOpenFileName(
            self,
            "Open audio",
            "",
            "Audio (*.mp3 *.wav *.flac)"
        )

        if filename:
            self.info_label.setText(filename)
            self.player.load(filename)

    def play(self):
        self.recorder.clear()
        self.timeline.setTaps([])

        self.player.play()
        self.timer.start()

        self.setFocus()

    def stop(self):
        self.player.stop()
        self.timer.stop()

    def keyPressEvent(self, event):
        if event.key() == Qt.Key_Space:

            tap_time = self.player.position()

            self.recorder.add_tap(tap_time)

            taps = self.recorder.get_taps()

            self.timeline.setTaps(taps)
            self.timeline.setDuration(self.player.duration())

    def update_ui(self):

        self.timeline.setPosition(self.player.position())
        self.timeline.setDuration(max(self.player.duration(), 1))

        bpm = self.analyzer.calculate_bpm(
            self.recorder.get_taps()
        )

        if bpm > 0:
            self.bpm_label.setText(f"BPM: {bpm:.1f}")
        else:
            self.bpm_label.setText("BPM: --")