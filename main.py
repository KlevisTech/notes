import sys
from PyQt5.QtWidgets import QApplication, QWidget, QTextEdit, QVBoxLayout, QLabel
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt

class QuickNotes(QWidget):
    def __init__(self):
        super().__init__()

        # Window Settings
        self.setWindowTitle("Quick Notes")
        self.setGeometry(300, 200, 500, 400)
        self.setStyleSheet("background-color: #1e1e2f; color: white;")

        # Main Layout
        layout = QVBoxLayout()

        # Title Label
        title = QLabel("Quick Notes")
        title.setAlignment(Qt.AlignCenter)
        title.setFont(QFont("Segoe UI", 20, QFont.Bold))
        title.setStyleSheet("color: #ffcc00; margin-bottom: 10px;")
        layout.addWidget(title)

        # Text Area
        self.note_area = QTextEdit()
        self.note_area.setFont(QFont("Segoe UI", 14))
        self.note_area.setPlaceholderText("Start typing your quick note...")
        self.note_area.setStyleSheet("""
            QTextEdit {
                background-color: #2c2c3c;
                border-radius: 12px;
                padding: 15px;
                color: white;
                border: 2px solid #ffcc00;
            }
            QTextEdit:focus {
                border: 2px solid #00d4ff;
            }
        """)
        layout.addWidget(self.note_area)

        # Set Layout
        self.setLayout(layout)

        # Focus on text area by default
        self.note_area.setFocus()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = QuickNotes()
    window.show()
    sys.exit(app.exec_())
