import os
import sys

root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.append(root_dir)

from app_instance import q_application
from SingleTextValidation import SingleTextValidation


class ValidateText(SingleTextValidation):
    def __init__(
        self, initial_text="", title="exemple title", label_text="Check if ok:"
    ):
        super().__init__(
            title=title,
            label_text=label_text,
        )
        self.text_input.setText(initial_text)
        self.button_signal.connect(self.on_return_and_close)

    def on_return_and_close(self, text):
        print(f"Returning text: {text}")
        self.returned_text = text
        self.close()

    @staticmethod
    def run(initial_text="", title="exemple title", label_text="Check if ok:"):
        window = ValidateText(initial_text, title, label_text)
        window.show()
        q_application.exec()
        return window.returned_text


if __name__ == "__main__":
    text = ValidateText.run()
    print(f"Returned text: {text}")
