from PySide6.QtWidgets import QWidget
from PySide6.QtCore import QThread, QTimer, Slot, Qt
from ui_play_animation import AnimationPlayer
from allsensors import AllSensors

class UiMenu(QWidget):
    def __init__(self, ui):
        super().__init__()
        self.ui = ui
        self.ph = None
        self.conductiveness = None
        self.degress = None

        for timer_widget in [self.ui.timer1, self.ui.timer2, self.ui.timer3]:
            timer_widget.setVisible(False)
        for timestamp in [self.ui.timestamp1, self.ui.timestamp2, self.ui.timestamp3]:
            timestamp.setAlignment(Qt.AlignCenter)
            timestamp.setText("")
        self.ui.percentage.setAlignment(Qt.AlignRight)

        # ------------------ Sensors Thread Setup ------------------
        self.sensors_thread = QThread()
        self.sensors_worker = AllSensors()
        self.sensors_worker.moveToThread(self.sensors_thread)
        self.sensors_worker.sensorsData.connect(self.displayThermalResult)
        self.sensors_worker.bat_infos.connect(self.updateBattery)
        self.sensors_thread.started.connect(self.sensors_worker.run)

        # ------------------ Animation ------------------
        self.gif_player = AnimationPlayer()
        self.gif_player.play(
            self.ui.animatedMenu,
            ":/programs/assets/animation/female-scientest.gif",
            100
        )

        # ------------------ Countdown Timer ------------------
        self.timer = QTimer()
        self.timer.timeout.connect(self.updateTimer)
        self.ui.startReading.clicked.connect(self.Action)
        self.startBattery()

    def startBattery(self):
        if not self.sensors_thread.isRunning():
            self.sensors_thread.start()
        self.sensors_worker.startBattery()

    # --- Slot to start sensors on button press ---
    @Slot()
    def Action(self):
        for timer_widget in [self.ui.timer1, self.ui.timer2, self.ui.timer3]:
            timer_widget.setVisible(True)

        self.seconds = 90
        self.timer.start(1000)

        self.ui.startReading.setEnabled(False)
        self.ui.startReading.setText("Reading...")
        self.ui.startReading.setStyleSheet(
            """QPushButton{
                    font: 700 16pt "Cantarell";
                    background-color: rgb(113, 113, 113);
                    border-radius: 15px;
                    color: rgb(255, 255, 255);
            }

            QPushButton:pressed {
                    background-color: rgb(85, 0, 127);
            }"""
        )

        # Start sensors loop
        self.ui.resultLabel2.setText("")
        self.ui.resultLabel3.setText("")
        self.ui.resultLabel4.setText("")

        self.sensors_worker.startSensors()

    @Slot()
    def setLabel(self, label, text, color_rgb):
        """Helper to center text, set color and font in QTextBrowser"""
        label.setAlignment(Qt.AlignCenter)
        label.setText(text)
        label.setStyleSheet(f"""
            QTextBrowser {{
                color: rgb{color_rgb};
                font: 600 16pt "Cantarell";
            }}
        """)

    def updateTimer(self):
        # Countdown logic
        if self.seconds > 0:
            for timer_widget, timestamp in zip(
                [self.ui.timer1, self.ui.timer2, self.ui.timer3],
                [self.ui.timestamp1, self.ui.timestamp2, self.ui.timestamp3]
            ):
                timer_widget.setValue(self.seconds)
                timestamp.setText(f"{self.seconds}s")
            self.seconds -= 1
            return

        self.timer.stop()
        self.sensors_worker.stopSensors()

        for timer_widget, timestamp in zip(
            [self.ui.timer1, self.ui.timer2, self.ui.timer3],
            [self.ui.timestamp1, self.ui.timestamp2, self.ui.timestamp3]
        ):
            timer_widget.setVisible(False)
            timestamp.setText("")

        self.ui.startReading.setEnabled(True)
        self.ui.startReading.setText("Start")
        self.ui.startReading.setStyleSheet(
            """QPushButton{
                    font: 700 16pt "Cantarell";
                    background-color: rgb(0, 85, 255);
                    border-radius: 15px;
                    color: rgb(255, 255, 255);
            }
            QPushButton:pressed {
                    background-color: rgb(85, 0, 127);
            }"""
        )

        # --- Display pH result ---
        if self.ph is not None:
            if 13.0 <= self.ph <= 14.0:
                self.setLabel(self.ui.resultLabel2, "Can cause severe tissue damage!", (94, 21, 158))
            elif 11.0 <= self.ph <= 12.9:
                self.setLabel(self.ui.resultLabel2, "Severe burns are possible", (0, 85, 255))
            elif 9.0 <= self.ph <= 10.9:
                self.setLabel(self.ui.resultLabel2, "May Irritate Skin!", (23, 188, 206))
            elif 7.0 <= self.ph <= 8.9:
                self.setLabel(self.ui.resultLabel2, "Very Safe!", (16, 190, 51))
            elif 4.0 <= self.ph <= 6.9:
                self.setLabel(self.ui.resultLabel2, "Can Cause Skin Irritation!", (255, 164, 17))
            elif 0.0 <= self.ph <= 3.9:
                self.setLabel(self.ui.resultLabel2, "Can Burn Skin!", (255, 7, 7))
        else:
            self.ui.resultLabel2.setText("")

        # --- Display temperature result ---
        if self.degress is not None:
            if 15.0 <= self.degress <= 45.0:
                self.setLabel(self.ui.resultLabel4, "Safe temperature!", (144, 255, 142))
            elif self.degress >= 46.0:
                self.setLabel(self.ui.resultLabel4, "Can Damage Skin!", (255, 47, 19))
            elif self.degress <= 14.9:
                self.setLabel(self.ui.resultLabel4, "Can cause permanent skin damage!", (82, 166, 255))
        else:
            self.ui.resultLabel4.setText("")

        # --- Display conductivity/salinity result ---
        if self.conductiveness is not None:
            if 0.0 <= self.conductiveness <= 9.9:
                self.setLabel(self.ui.resultLabel3, "Safe!", (144, 255, 142))
            elif 6.0 <= self.conductiveness <= 29.9:
                self.setLabel(self.ui.resultLabel3, "Not Safe if intake too Much!", (255, 47, 19))
            else:  # 30 or more
                self.setLabel(self.ui.resultLabel3, "Extremely harmful if ingested", (82, 166, 255))
        else:
            self.ui.resultLabel3.setText("")

        # --- Reset readings ---
        self.ph = None
        self.conductiveness = None
        self.degress = None

    @Slot(float, float, float)
    def displayThermalResult(self, temperature, ph, conductivity):
        self.ui.temperatureLevel.setValue(round(temperature, 1))
        self.ui.phLevel.setValue(round(ph, 1))
        self.ui.salinityLevel.setValue(round(conductivity, 1))

        self.degress = round(temperature, 1)
        self.ph = round(ph, 1)
        self.conductiveness = round(conductivity, 1)

    @Slot(list)
    def updateBattery(self, data=[]):
        self.ui.voltage.setText(f"{data[0]:.3f} V")
        self.ui.shunt.setText(f"{data[1]:.3f} mV")
        self.ui.current.setText(f"{data[2]:.3f} mA")
        self.ui.power.setText(f"{data[3]:.3f} mW")
        if data[4] == 1:
            self.ui.charging.setText("AC Power")
            self.ui.chargingIndicator1.show()
            self.ui.chargingIndicator.show()
        else:
            self.ui.charging.setText("Unplug")
            self.ui.chargingIndicator1.hide()
            self.ui.chargingIndicator.hide()

        voltage = data[0]
        if voltage > 11.5:
            value, percent = 100, "100%"
        elif voltage > 11.0:
            value, percent = 75, "75%"
        elif voltage > 10.6:
            value, percent = 50, "50%"
        elif voltage > 10.2:
            value, percent = 25, "25%"
        elif voltage > 9.8:
            value, percent = 10, "10%"
        else:
            value, percent = 5, "5%"

        self.ui.Battery.setValue(value)
        self.ui.progressBar_2.setValue(value)
        self.ui.percentage.setText(percent)

    def resetAll(self):
        self.timer.stop()
        self.sensors_worker.stopSensors()
        self.sensors_worker.stopBattery()
        self.sensors_thread.quit()
        self.sensors_thread.wait()
        self.ui.startReading.setEnabled(True)
