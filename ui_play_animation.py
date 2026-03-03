from PySide6.QtGui import QMovie
from PySide6.QtWidgets import QLabel
from PySide6.QtCore import QObject, Qt
import assets_rc

class AnimationPlayer(QObject):
    def __init__(self):
        super().__init__()
        self._movies = {}

    def play(self, label: QLabel, gif_path: str, speed: int):
        if label in self._movies:
            self.stop(label)

        movie = QMovie(gif_path)
        movie.setCacheMode(QMovie.CacheNone)
        movie.setSpeed(speed)

        if label.size().isValid():
            movie.setScaledSize(label.size())

        label.setAlignment(Qt.AlignCenter)
        label.setScaledContents(False)
        label.setMovie(movie)

        movie.start()
        self._movies[label] = movie

    def stop(self, label: QLabel):
        movie = self._movies.pop(label, None)
        if movie:
            movie.stop()
            movie.deleteLater()
            label.clear()

    def pause(self, label: QLabel):
        movie = self._movies.get(label)
        if movie:
            movie.setPaused(True)

    def resume(self, label: QLabel):
        movie = self._movies.get(label)
        if movie:
            movie.setPaused(False)

    def stop_all(self):
        for label in list(self._movies.keys()):
            self.stop(label)
