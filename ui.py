# ui.py

import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout

class App(QWidget):
    def __init__(self):
        super().__init__()
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle('Simple PyQt5 UI')
        layout = QVBoxLayout()
        label = QLabel('Hello, PyQt5!')
        layout.addWidget(label)
        self.setLayout(layout)
        self.show()

if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = App()
    sys.exit(app.exec_())