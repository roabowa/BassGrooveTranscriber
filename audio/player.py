from PySide6.QtCore import QUrl
from PySide6.QtMultimedia import QMediaPlayer, QAudioOutput

class AudioPlayer:

    def __init__(self):

        self.audio_output = QAudioOutput()
        self.player = QMediaPlayer()
        self.player.setAudioOutput(self.audio_output)

    def load(self, filename):
        self.player.setSource(QUrl.fromLocalFile(filename))

    def play(self):
        self.player.play()

    def pause(self):
        self.player.pause()

    def stop(self):
        self.player.stop()

    def position(self):
        return self.player.position()

    def duration(self):
        return self.player.duration()
    

