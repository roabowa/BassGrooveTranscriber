from PySide6.QtWidgets import (
    QWidget,
    QPushButton,
    QLabel,
    QFileDialog,
    QVBoxLayout,
    QListWidget,
)

from PySide6.QtCore import Qt

from audio.player import AudioPlayer
from tap.recorder import TapRecorder


class MainWindow(QWidget):

    def __init__(self):

        super().__init__()

        self.setWindowTitle("Bass Groove Transcriber")
        self.resize(600, 450)

        self.player = AudioPlayer()
        self.recorder = TapRecorder()

        self.info = QLabel("Geen bestand geladen")

        self.tap_list = QListWidget()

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

        layout.addWidget(self.tap_list)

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
        self.tap_list.clear()
        self.player.play()

    def keyPressEvent(self, event):

        if event.key() == Qt.Key_Space:

            t = self.player.position()

            self.recorder.add_tap(t)

            self.tap_list.addItem(f"{t} ms")