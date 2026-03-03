from PySide6.QtWidgets import QWidget
from PySide6.QtGui import QPainter, QPen, QColor
from PySide6.QtCore import QRectF


class CircularProgress(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self._value = 0
        self._max_value = 90
        self._thickness = 10
        self._bg_color = QColor("#2c2c2c")
        self._progress_color = QColor("#00c853")

    def setValue(self, value):
        self._value = max(0, min(value, self._max_value))
        self.update()

    def paintEvent(self, event):
        width = self.width()
        height = self.height()
        size = min(width, height)

        rect = QRectF(
            self._thickness,
            self._thickness,
            size - self._thickness * 2,
            size - self._thickness * 2,
        )

        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)

        pen = QPen(self._bg_color, self._thickness)
        painter.setPen(pen)
        painter.drawEllipse(rect)

        pen.setColor(self._progress_color)
        painter.setPen(pen)

        angle = int(360 * (self._value / self._max_value))
        painter.drawArc(rect, 90 * 16, -angle * 16)

        painter.end()
