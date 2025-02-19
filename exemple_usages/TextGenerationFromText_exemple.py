import os
import sys
from PyQt6.QtWidgets import QApplication
from PyQt6.QtCore import pyqtSignal

root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.append(root_dir)

from app_instance import q_application
from TextGenerationFromText import TextGenerationFromText


class TextProcessingWindow(TextGenerationFromText):
    def __init__(self, initial_text1="", initial_text2="", processing_function=None):
        super().__init__(
            title="Text Processing",
            button1_text="Regenerate Right Text",
            button2_text="Return and Close",
        )
        self.text_input1.setText(initial_text1)
        self.text_input2.setText(initial_text2)
        self.processing_function = processing_function or (lambda text: text.upper())
        self.button1_signal.connect(self.on_regenerate_right_text)
        self.button2_signal.connect(self.on_return_and_close)

    def on_regenerate_right_text(self):
        # Corrected to use toPlainText()
        processed_text = self.processing_function(self.text_input1.toPlainText())
        self.text_input2.setText(processed_text)
        print(f"Regenerated text: {processed_text}")

    def on_return_and_close(self, text):
        print(f"Returning text: {text}")
        self.close()

    @staticmethod
    def run():
        def sample_processing_function(text):
            return text[::-1]  # Example: reversing text

        window = TextProcessingWindow("Hello", "", sample_processing_function)
        window.show()
        q_application.exec()


if __name__ == "__main__":
    TextProcessingWindow.run()
