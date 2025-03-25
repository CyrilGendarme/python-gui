# app_instance.py
import sys
from PyQt6.QtWidgets import QApplication

# Ensure there's only one QApplication instance
q_application = QApplication.instance()  # Check if an instance already exists
if q_application is None:
    q_application = QApplication(sys.argv)  # Create only if it does not exist
