from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QPushButton,
    QTextEdit,
    QLabel,
)
from PyQt6.QtCore import pyqtSignal, Qt


class SingleTextValidation(QWidget):
    button_signal = pyqtSignal(str)

    def __init__(
        self,
        title="Generic Text Form",
        label_text="Text 1:",
        button_text="Validate",
        width=400,
        height=200,
    ):
        super().__init__()
        self.setWindowTitle(title)
        self.setGeometry(100, 100, width, height)  # Geometry passed as args

        layout = QVBoxLayout()

        # Create a layout for the labels and text areas to keep them side by side
        text_layout = QHBoxLayout()

        # First label and text area (label1 above text_input1)
        label = QLabel(label_text, self)
        label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.text_input = QTextEdit(self)

        # Create a layout for each label + text area combination
        form_layout = QVBoxLayout()
        form_layout.addWidget(label)
        form_layout.addWidget(self.text_input)

        # Add the two form layouts side by side
        text_layout.addLayout(form_layout)

        layout.addLayout(text_layout)

        # Button layout
        button_layout = QHBoxLayout()
        self.button1 = QPushButton(button_text, self)
        self.button1.clicked.connect(self.on_button_clicked)
        button_layout.addWidget(self.button1)

        layout.addLayout(button_layout)

        self.setLayout(layout)

    def on_button_clicked(self):
        self.button_signal.emit(self.text_input.toPlainText())
        self.close()
