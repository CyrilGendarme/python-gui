import os
import sys
from PyQt6.QtWidgets import (
    QApplication,
)
from PyQt6.QtCore import pyqtSignal

root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.append(root_dir)

from app_instance import q_application
from TwoOptionsButtons import TwoOptionsButtons

# from TwoOptionsButtons import TwoOptionsButtons


# Exemple usage
class CaptchaWaitWindow(TwoOptionsButtons):
    captcha_result_signal = pyqtSignal(bool)

    def __init__(self):
        super().__init__(
            title="Captcha spotted",
            label_text="Is the CAPTCHA solved?",
            button1_text="Yes",
            button2_text="No",
        )
        self.button1_signal.connect(self.on_yes_clicked)
        self.button2_signal.connect(self.on_no_clicked)

    def on_yes_clicked(self):
        self.captcha_result_signal.emit(True)
        self.close()

    def on_no_clicked(self):
        self.captcha_result_signal.emit(False)
        self.close()

    @staticmethod
    def run():
        window = CaptchaWaitWindow()
        window.captcha_result_signal.connect(
            lambda result: print(f"Captcha result: {result}")
        )
        window.show()
        q_application.exec()
        return window


if __name__ == "__main__":
    CaptchaWaitWindow.run()
