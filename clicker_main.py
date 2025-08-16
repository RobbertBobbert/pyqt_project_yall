import sys
from PyQt6.QtWidgets import QApplication, QWidget, QPushButton, QLabel, QLineEdit

from clicker import Ui_Form

class Widget(QWidget, Ui_Form):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.value = 0
        self.pushButton_plus.clicked.connect(self.plus)
        self.pushButton_minus.clicked.connect(self.minus)

    def plus(self):
        try:
            value = int(self.lineEdit.text())
            self.value += value
            self.label.setText(str(self.value))
            self.label_error.setText(str(""))
        except Exception as e:
            self.label_error.setText(str(e))

    def minus(self):
        try:
            value = int(self.lineEdit.text())
            self.value -= value
            self.label.setText(str(self.value))
            self.label_error.setText(str(""))
        except Exception as e:
            self.label_error.setText(str(e))

app = QApplication(sys.argv)
win = Widget()
win.show()
sys.exit(app.exec())