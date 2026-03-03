from PySide6.QtWidgets import QWidget
from PySide6.QtGui import QPainter, QPen, QFont, QColor
from PySide6.QtCore import QRectF, Qt

class HalfMoonProgressCon(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self._cond_value = 0.0        # Actual pH value
        self._percent = 0.0         # Percent for the arc (0–100)
        self._color = QColor("cyan")
        self._text_color = QColor("white")
        self.setMinimumSize(100, 50)

    def setValue(self, cond_value):
        min_val = 0.0
        max_val = 50.0   # max conductivity your probe can measure
        mid_val = (min_val + max_val) / 2

        self._cond_value = max(min_val, min(max_val, float(cond_value)))
        self._percent = ((self._cond_value - min_val) / (max_val - min_val)) * 100.0

        # Color interpolation Green → Yellow → Red
        if self._cond_value <= mid_val:
            ratio = (self._cond_value - min_val) / (mid_val - min_val)
            r = int(0 + 255 * ratio)
            g = 255
            b = 0
        else:
            ratio = (self._cond_value - mid_val) / (max_val - mid_val)
            r = 255
            g = int(255 * (1 - ratio))
            b = 0

        self._color = QColor(r, g, b)
        self.update()

    def setColor(self, color):
        """Manually override arc color"""
        self._color = QColor(color) if not isinstance(color, QColor) else color
        self.update()

    def setTextColor(self, color):
        """Manually override text color"""
        self._text_color = QColor(color) if not isinstance(color, QColor) else color
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)

        # Original fixed half-moon rectangle (same as your first working widget)
        rect = QRectF(10, self.height() - self.width() + 10,
                      self.width() - 20, self.width() - 20)

        # Draw arc using percent
        pen = QPen(self._color, 12)
        pen.setCapStyle(Qt.RoundCap)
        painter.setPen(pen)
        span = int(round(180 * self._percent / 100))
        painter.drawArc(rect, 180 * 16, -span * 16)

        painter.setPen(self._text_color)
        font = QFont("Arial", 12)
        font.setBold(True)
        painter.setFont(font)
        if self._cond_value >= 1000:
            text = f"{self._cond_value / 1000:.2f} mS"
        else:
            text = f"{self._cond_value:.1f} mS"
        painter.drawText(rect, Qt.AlignCenter, text)
