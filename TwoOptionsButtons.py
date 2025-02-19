from PyQt6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QPushButton,
    QLabel,
    QLineEdit,
)
from PyQt6.QtCore import pyqtSignal


class TwoOptionsButtons(QWidget):
    button1_signal = pyqtSignal()
    button2_signal = pyqtSignal()

    def __init__(
        self,
        title="Generic Form",
        label_text="Generic Label",
        button1_text="Button 1",
        button2_text="Button 2",
    ):
        super().__init__()
        self.setWindowTitle(title)
        self.setGeometry(100, 100, 300, 150)
        layout = QVBoxLayout()

        self.label = QLabel(label_text, self)
        layout.addWidget(self.label)

        self.button1 = QPushButton(button1_text, self)
        self.button1.clicked.connect(self.on_button1_clicked)
        layout.addWidget(self.button1)

        self.button2 = QPushButton(button2_text, self)
        self.button2.clicked.connect(self.on_button2_clicked)
        layout.addWidget(self.button2)

        self.setLayout(layout)

    def on_button1_clicked(self):
        self.button1_signal.emit()

    def on_button2_clicked(self):
        self.button2_signal.emit()
