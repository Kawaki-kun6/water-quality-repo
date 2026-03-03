from PySide6.QtWidgets import QWidget
from PySide6.QtGui import QPainter, QPen, QFont, QColor
from PySide6.QtCore import QRectF, Qt


class HalfMoonProgress(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self._value = 0
        self._color = QColor("cyan")
        self._text_color = QColor("white")
        self.setMinimumSize(100, 50)

    def setValue(self, temp_value):
        min_temp = 0.0
        max_temp = 100.0
        mid_temp = (min_temp + max_temp) / 2

        # Clamp value
        self._value = max(min_temp, min(max_temp, float(temp_value)))

        # Percent for arc (0–100)
        self._percent = ((self._value - min_temp) / (max_temp - min_temp)) * 100.0

        # Color gradient: Blue → Green → Red
        if self._value <= mid_temp:
            # Interpolate Blue → Green
            ratio = (self._value - min_temp) / (mid_temp - min_temp)
            r = 0
            g = int(255 * ratio)
            b = int(255 * (1 - ratio))
        else:
            # Interpolate Green → Red
            ratio = (self._value - mid_temp) / (max_temp - mid_temp)
            r = int(255 * ratio)
            g = int(255 * (1 - ratio))
            b = 0

        self._color = QColor(r, g, b)
        self.update()

    def setColor(self, color):
        self._color = QColor(color) if not isinstance(color, QColor) else color
        self.update()

    def setTextColor(self, color):
        self._text_color = QColor(color) if not isinstance(color, QColor) else color
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)

        rect = QRectF(10, self.height() - self.width() + 10,
                      self.width() - 20, self.width() - 20)

        pen = QPen(self._color, 12)
        pen.setCapStyle(Qt.RoundCap)
        painter.setPen(pen)
        span = int(180 * self._value / 100)
        painter.drawArc(rect, 180 * 16, -span * 16)

        painter.setPen(self._text_color)
        font = QFont("Arial", 12)
        font.setBold(True)
        painter.setFont(font)
        text = f"{self._value} °C"
        painter.drawText(rect, Qt.AlignCenter, text)
