from PySide6.QtCore import QObject, Signal
import time
import socket
import httpx

SUPABASE_URL = "https://wgpkladxowmirmubsrkv.supabase.co"
SUPABASE_KEY = "sb_publishable_v2rslbNiAFk6t5Qiau9qeA_gVtpfepx"


class UiStartup(QObject):
    finished = Signal(bool)
    progress = Signal(int, str)

    def __init__(self, parent=None):
        super().__init__(parent)
        self._stop_flag = False  # in case you want to cancel
        self.SUPABASE_URL = "https://wgpkladxowmirmubsrkv.supabase.co"
        self.SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6IndncGtsYWR4b3dtaXJtdWJzcmt2Iiwicm9sZSI6ImFub24iLCJpYXQiOjE3NjcyNjM4NTMsImV4cCI6MjA4MjgzOTg1M30.ETowKepKn5IjLC8yvNwkVWvIMrBxuZVlBrEsoNfs0yE"

    def stop(self):
        self._stop_flag = True

    def _run(self):
        try:
            self.progress.emit(5, "Initializing Dependencies...")
            time.sleep(0.5)
            if self._stop_flag: return self.finished.emit(False)

            self.progress.emit(10, "Detecting Network...")
            time.sleep(0.5)

            if not self.is_connected_to_internet():
                self.progress.emit(25, "No Internet Access!")

            time.sleep(2)
            self.progress.emit(15, "Internet Access!")
            time.sleep(0.5)
            if self._stop_flag: return self.finished.emit(False)

            self.progress.emit(30, "Contacting Server...")
            ok = self.check_supabase()
            if ok:
                self.progress.emit(50, "Cloud Responded!")
            else:
                self.progress.emit(49, "Server is down...")

            time.sleep(2)
            self.progress.emit(100, "Startup Complete")
            self.finished.emit(True)
        except Exception as e:
            print("Startup thread error:", e)
            self.finished.emit(False)


    def is_connected_to_internet(self):
        try:
            socket.create_connection(("8.8.8.8", 53), timeout=3)
            return True
        except Exception:
            return False

    def check_supabase(self):
        try:
            headers = {
                "apikey": self.SUPABASE_KEY,
                "Authorization": f"Bearer {self.SUPABASE_KEY}",
                "Content-Type": "application/json"
            }

            with httpx.Client(timeout=5) as client:
                r = client.get(
                    f"{self.SUPABASE_URL}/rest/v1/wateryquality?select=id&limit=1",
                    headers=headers
                )

            return r.status_code == 200

        except Exception as e:
            print("Supabase connection error:", e)
            return False
