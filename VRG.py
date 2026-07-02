import sys

from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QPushButton,
    QFileDialog,
    QLabel,
    QVBoxLayout
)

from PySide6.QtCore import QUrl, Qt, QElapsedTimer
from PySide6.QtMultimedia import QMediaPlayer, QAudioOutput


class BassGrooveWindow(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Bass Groove Transcriber")
        self.resize(500, 200)

        # Audio
        self.audio_output = QAudioOutput()
        self.player = QMediaPlayer()
        self.player.setAudioOutput(self.audio_output)

        # Timing + taps
        self.timer = QElapsedTimer()
        self.taps = []

        # UI
        self.info = QLabel("Geen bestand geladen")

        self.btn_open = QPushButton("Open MP3")
        self.btn_play = QPushButton("Play")
        self.btn_pause = QPushButton("Pause")
        self.btn_stop = QPushButton("Stop")

        layout = QVBoxLayout()
        layout.addWidget(self.info)
        layout.addWidget(self.btn_open)
        layout.addWidget(self.btn_play)
        layout.addWidget(self.btn_pause)
        layout.addWidget(self.btn_stop)
        self.setLayout(layout)

        # Signals
        self.btn_open.clicked.connect(self.open_file)
        self.btn_play.clicked.connect(self.start_playback)
        self.btn_pause.clicked.connect(self.player.pause)
        self.btn_stop.clicked.connect(self.player.stop)

    # ------------------------
    # FILE LOADING
    # ------------------------
    def open_file(self):
        filename, _ = QFileDialog.getOpenFileName(
            self,
            "Open audio",
            "",
            "Audio (*.mp3 *.wav *.flac)"
        )

        if filename:
            self.info.setText(filename)
            self.player.setSource(QUrl.fromLocalFile(filename))

    # ------------------------
    # PLAYBACK + TIMER
    # ------------------------
    def start_playback(self):
        self.taps = []
        self.player.play()
        self.timer.start()
        print("Playback started - tap met SPACE")

    # ------------------------
    # KEY INPUT (SPATIEBALK)
    # ------------------------
    def keyPressEvent(self, event):
        if event.key() == Qt.Key_Space:
            self.record_tap()

    def record_tap(self):
        if self.timer.isValid():
            t = self.timer.elapsed()
            self.taps.append(t)
            print(f"Tap: {t} ms")

    # ------------------------
    # OPTIONAL CLEAN OUTPUT
    # ------------------------
    def closeEvent(self, event):
        print("\n=== FINAL TAPS ===")
        print(self.taps)
        event.accept()


# ------------------------
# RUN APP
# ------------------------
app = QApplication(sys.argv)

window = BassGrooveWindow()
window.show()

sys.exit(app.exec())