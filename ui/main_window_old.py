from PySide6.QtWidgets import (
    QWidget,
    QPushButton,
    QLabel,
    QFileDialog,
    QVBoxLayout,
    QListWidget,
)

from PySide6.QtCore import Qt
from PySide6.QtCore import QTimer
from audio.player import AudioPlayer
from tap.recorder import TapRecorder
from tap.rhythm_analyzer import RhythmAnalyzer
from ui.timeline import TimelineWidget


class MainWindow(QWidget):

    def __init__(self):

        super().__init__()

        self.setWindowTitle("Bass Groove Transcriber")
        self.resize(600, 450)
        self.setFocusPolicy(Qt.StrongFocus)
        self.setFocus()
        

        self.player = AudioPlayer()
        self.recorder = TapRecorder()
        self.analyzer = RhythmAnalyzer()
        self.timer = QTimer()
        self.timer.setInterval(30)  # ~33fps
        self.timer.timeout.connect(self.update_ui)

        self.info = QLabel("Geen bestand geladen")

        self.timeline = TimelineWidget()
        self.timeline.setDuration(1)
        self.btn_open = QPushButton("Open")
        self.btn_play = QPushButton("Play")
        self.btn_pause = QPushButton("Pause")
        self.btn_stop = QPushButton("Stop")

        layout = QVBoxLayout()

        layout.addWidget(self.info)
        layout.addWidget(self.btn_open)
        layout.addWidget(self.btn_play)
        layout.addWidget(self.btn_pause)
        layout.addWidget(self.btn_stop)

        layout.addWidget(QLabel("Taps"))

        layout.addWidget(self.timeline)

        self.setLayout(layout)

        self.btn_open.clicked.connect(self.open_file)
        self.btn_play.clicked.connect(self.play)
        self.btn_pause.clicked.connect(self.player.pause)
        self.btn_stop.clicked.connect(self.player.stop)

    def open_file(self):

        filename, _ = QFileDialog.getOpenFileName(
            self,
            "Open audio",
            "",
            "Audio (*.mp3 *.wav *.flac)"
        )

        if filename:
            self.info.setText(filename)
            self.player.load(filename)

    def play(self):
        self.recorder.clear()
        self.timeline.setTaps([])
        self.player.play()
        self.timer.start()

    def keyPressEvent(self, event):

        if event.key() == Qt.Key_Space:

            t = self.player.position()

            self.recorder.add_tap(t)
            self.timeline.setTaps(self.recorder.get_taps())
            self.timeline.setDuration(self.player.duration())
    
    def update_ui(self):
        position = self.player.position()
        duration = self.player.duration()

        self.timeline.setPosition(position)
        self.timeline.setDuration(duration)

        bpm = self.analyzer.calculate_bpm(
            self.recorder.get_taps()
        )

        print(f"BPM: {bpm:.1f}")


    self.analyzer = RhythmAnalyzer()    
    