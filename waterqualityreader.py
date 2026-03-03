import sys
from PySide6.QtCore import Qt, QThread, QTimer
from PySide6.QtWidgets import QApplication, QMainWindow

# Important:
# You need to run the following command to generate the ui_form.py file
#     pyside6-uic form.ui -o ui_form.py, or
#     pyside2-uic form.ui -o ui_form.py

from ui_form import Ui_WaterQualityReader
from ui_startup import UiStartup
from ui_menu import UiMenu

class WaterQualityReader(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.ui = Ui_WaterQualityReader()
        self.ui.setupUi(self)
        self.menu = None

        self.ui.stackedWidget.setCurrentIndex(0)
        self.setWindowFlags(Qt.Window | Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint)
        self.showFullScreen()

        self.setWindowOpacity(1.0)

        self.startup = UiStartup()
        self.thread = QThread()
        self.startup.moveToThread(self.thread)
        self.startup.progress.connect(self.on_progress)
        self.startup.finished.connect(self.on_startup_finished)

        self.thread.started.connect(self.startup._run)
        self.thread.start()

        QTimer.singleShot(100, self.startup._run)

    def on_progress(self, value, text):
        self.ui.progressBar.setValue(value)
        self.ui.loadingLabel.setText(f"<b>{text}</b>")
        self.ui.loadingLabel.setAlignment(Qt.AlignCenter)

    def on_startup_finished(self, success):
        # Stop the worker loop (safe)
        self.startup.stop()

        # Quit and wait for the thread
        self.thread.quit()
        self.thread.wait()

        # Delete objects
        self.startup.deleteLater()
        self.thread.deleteLater()

        if success:
            self.menu = UiMenu(self.ui)
            self.ui.stackedWidget.setCurrentIndex(1)


if __name__ == "__main__":
    QApplication.setAttribute(Qt.AA_SynthesizeTouchForUnhandledMouseEvents, True)
    app = QApplication(sys.argv)
    window = WaterQualityReader()
    window.show()
    sys.exit(app.exec())
