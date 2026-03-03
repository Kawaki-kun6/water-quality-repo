from PySide6.QtCore import QObject, Signal
import time

class BatteryInfo(QObject):
   # [voltage, shunt, current, power]

    def __init__(self, parent=None):
        super().__init__(parent)

        self.running = False

    def runBattery(self):
        self.running = True

    def stopBattery(self):
        self.running = False

    def run(self):
        # Replace with your actual INA219 readings
        while self.running:

            time.sleep(0.5)
