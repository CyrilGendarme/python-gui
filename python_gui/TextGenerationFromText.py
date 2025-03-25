from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QPushButton,
    QTextEdit,
    QLabel,
)
from PyQt6.QtCore import pyqtSignal, Qt


class TextGenerationFromText(QWidget):
    button1_signal = pyqtSignal()
    button2_signal = pyqtSignal(str)

    def __init__(
        self,
        title="Generic Text Form",
        label1_text="Text 1:",
        label2_text="Text 2:",
        button1_text="Button 1",
        button2_text="Button 2",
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
        label1 = QLabel(label1_text, self)
        label1.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.text_input1 = QTextEdit(self)

        # Second label and text area (label2 above text_input2)
        label2 = QLabel(label2_text, self)
        label2.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.text_input2 = QTextEdit(self)

        # Create a layout for each label + text area combination
        form_layout1 = QVBoxLayout()
        form_layout1.addWidget(label1)
        form_layout1.addWidget(self.text_input1)

        form_layout2 = QVBoxLayout()
        form_layout2.addWidget(label2)
        form_layout2.addWidget(self.text_input2)

        # Add the two form layouts side by side
        text_layout.addLayout(form_layout1)
        text_layout.addLayout(form_layout2)

        layout.addLayout(text_layout)

        # Button layout
        button_layout = QHBoxLayout()
        self.button1 = QPushButton(button1_text, self)
        self.button1.clicked.connect(self.on_button1_clicked)
        button_layout.addWidget(self.button1)

        self.button2 = QPushButton(button2_text, self)
        self.button2.clicked.connect(self.on_button2_clicked)
        button_layout.addWidget(self.button2)

        layout.addLayout(button_layout)

        self.setLayout(layout)

    def on_button1_clicked(self):
        self.button1_signal.emit()

    def on_button2_clicked(self):
        # Corrected to use toPlainText() instead of text()
        self.button2_signal.emit(self.text_input2.toPlainText())
        self.close()
