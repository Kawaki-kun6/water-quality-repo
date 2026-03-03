from PySide6.QtCore import QObject, Signal, Slot
import os
import time
import RPi.GPIO as GPIO
import board
import busio
import adafruit_ina219
import adafruit_ads1x15.ads1115 as ADS
from adafruit_ads1x15.analog_in import AnalogIn
from supabase import create_client

class AllSensors(QObject):
    sensorsData = Signal(float, float, float)  # temperature, pH, conductivity
    bat_infos = Signal(list)

    def __init__(self, parent=None):
        super().__init__(parent)

        GPIO.setmode(GPIO.BCM)
        GPIO.setup(17, GPIO.IN)
        self.running = False
        self.battery = False
        self.data = {}

        self.SUPABASE_URL = "https://wgpkladxowmirmubsrkv.supabase.co"
        self.SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6IndncGtsYWR4b3dtaXJtdWJzcmt2Iiwicm9sZSI6ImFub24iLCJpYXQiOjE3NjcyNjM4NTMsImV4cCI6MjA4MjgzOTg1M30.ETowKepKn5IjLC8yvNwkVWvIMrBxuZVlBrEsoNfs0yE"
        self.supabase = create_client(self.SUPABASE_URL, self.SUPABASE_KEY)

        # DS18B20 thermal sensor path
        self.sensor_path = "/sys/bus/w1/devices/28-3ce7f649609f/w1_slave"
        self.gpio_state = GPIO.input(17)
        # I2C ADS1115 setup
        try:
            i2c = busio.I2C(board.SCL, board.SDA)
            self.ads = ADS.ADS1115(i2c)
            self.ads.gain = 1
            self.chan_ph = AnalogIn(self.ads, 2)
            self.chan_conductivity = AnalogIn(self.ads, 3)
            print("ADS1115 detected.")
        except Exception as e:
            print("ADS1115 not detected:", e)
            self.ads = None
            self.chan_ph = None
            self.chan_conductivity = None

        # INA219 setup
        try:
            self.ina219 = adafruit_ina219.INA219(i2c)
            print("INA219 detected.")
        except Exception as e:
            print("INA219 not detected:", e)
            self.ina219 = None

    @Slot()
    def startSensors(self):
        """Start the main sensor loop"""
        self.running = True
        print("Sensors started")
        self.data = {}

    @Slot()
    def stopSensors(self):
        """Stop the main sensor loop"""
        self.running = False
        print("Sensors stopped")
        response = self.supabase.table("wateryquality").insert(self.data).execute()
        print(response)

    @Slot()
    def startBattery(self):
        """Start battery monitoring loop"""
        self.battery = True
        print("Battery monitoring started")

    @Slot()
    def stopBattery(self):
        """Stop battery monitoring loop"""
        self.battery = False
        print("Battery monitoring stopped")

    @Slot()
    def run(self):
        """Main loop for sensors and battery monitoring"""
        ph_value = 0.0
        conductivity_value = 0.0
        pauser = 0

        while self.running or self.battery:
            # Battery monitoring
            if self.battery:
                pauser += 1
                try:
                    if self.ina219:
                        bus_voltage = self.ina219.bus_voltage       # Volts
                        shunt_voltage = self.ina219.shunt_voltage   # Volts
                        current = self.ina219.current               # mA
                        power = self.ina219.power
                        self.gpio_state = GPIO.input(17 )
                        if self.gpio_state == GPIO.HIGH:
                            powerdetect = 1
                        else:
                            powerdetect = 0

                        if pauser == 24:
                            self.bat_infos.emit([
                                bus_voltage,
                                shunt_voltage,
                                current,
                                power,
                                powerdetect
                            ])
                            pauser = 0
                except Exception as e:
                    print(f"Battery read error: {e}")

            # Sensor monitoring
            if self.running:
                temperature = self.read_thermal_sensor() or 0.0

                if self.chan_ph:
                    try:
                        ph_value = self.convert_voltage_to_ph(self.chan_ph.voltage)
                        print("Raw pH voltage:", self.chan_ph.voltage)
                    except Exception:
                        ph_value = 0.0

                if self.chan_conductivity:
                    try:
                        conductivity_value = self.convert_voltage_to_conductivity(self.chan_conductivity.voltage)
                        print("Raw conductivity voltage:", self.chan_conductivity.voltage   )
                    except Exception:
                        conductivity_value = 0.0

                self.sensorsData.emit(temperature, ph_value, conductivity_value)
                self.data = {
                    "phSensor": round(ph_value, 1),
                    "salinity": round(conductivity_value, 1),
                    "temperature": round(temperature, 1)
                }
            time.sleep(0.05)

    # --- Helper conversion methods ---
    def read_thermal_sensor(self):
        try:
            if not os.path.exists(self.sensor_path):
                return None
            with open(self.sensor_path) as f:
                lines = f.readlines()
            if len(lines) >= 2 and "t=" in lines[1]:
                return float(lines[1].split("t=")[-1].strip()) / 1000.0
            return None
        except Exception as e:
            print(f"Error reading DS18B20: {e}")
            return None

    def convert_voltage_to_ph(self, voltage):
        slope = -54.95
        offset = 120.7
        ph = slope * voltage + offset
        return max(0.0, min(ph, 14.0))

    def convert_voltage_to_conductivity(self, voltage):
        slope = 6.3   # mS/cm per Volt
        offset = 0.0  # mS/cm at 0 V
        conductivity = slope * voltage + offset
        return max(0.0, min(conductivity, 50.0))  # assuming 20 mS/cm max
