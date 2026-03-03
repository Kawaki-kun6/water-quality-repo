from PySide6.QtWidgets import QWidget
from PySide6.QtGui import QPainter, QPen, QFont, QColor
from PySide6.QtCore import QRectF, Qt

class HalfMoonProgressPh(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self._ph_value = 0.0        # real pH to display
        self._percent = 0.0         # internal percent for arc
        self._color = QColor("cyan")
        self._text_color = QColor("white")
        self.setMinimumSize(100, 50)

    def setValue(self, ph_value):
        # Clamp pH between 0 and 14
        self._ph_value = max(0.0, min(14.0, float(ph_value)))
        # Convert pH → percent for arc
        self._percent = (self._ph_value / 14.0) * 100.0

        # Smooth coloring: Red → Green → Blue
        if self._ph_value <= 7:
            ratio = self._ph_value / 7.0
            r = int(255 * (1 - ratio))
            g = int(255 * ratio)
            b = 0
        else:
            ratio = (self._ph_value - 7.0) / 7.0
            r = 0
            g = int(255 * (1 - ratio))
            b = int(255 * ratio)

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

        # Keep original fixed rectangle like your first version
        rect = QRectF(10, self.height() - self.width() + 10,
                      self.width() - 20, self.width() - 20)

        # Arc uses internal percent
        pen = QPen(self._color, 12)
        pen.setCapStyle(Qt.RoundCap)
        painter.setPen(pen)
        span = int(180 * self._percent / 100)
        painter.drawArc(rect, 180 * 16, -span * 16)

        # Text uses real pH value
        painter.setPen(self._text_color)
        font = QFont("Arial", 12)
        font.setBold(True)
        painter.setFont(font)
        text = f"{self._ph_value:.1f} pH"
        painter.drawText(rect, Qt.AlignCenter, text)
