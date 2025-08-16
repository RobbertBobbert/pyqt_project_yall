import sys
from PyQt6.QtWidgets import QApplication, QWidget, QPushButton, QLCDNumber

from calc import Ui_Calculator

class Widget(QWidget, Ui_Calculator):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.entry_value = "0"
        self.operations = []
        self.current_value = "0"
        self.memo_value = "0"
        self.pushButton_0.clicked.connect(self.zero)
        self.pushButton_1.clicked.connect(self.one)
        self.pushButton_2.clicked.connect(self.two)
        self.pushButton_3.clicked.connect(self.three)
        self.pushButton_4.clicked.connect(self.four)
        self.pushButton_5.clicked.connect(self.five)
        self.pushButton_6.clicked.connect(self.six)
        self.pushButton_7.clicked.connect(self.seven)
        self.pushButton_8.clicked.connect(self.eight)
        self.pushButton_9.clicked.connect(self.nine)
        self.pushButton_dot.clicked.connect(self.dot)
        self.pushButton_C.clicked.connect(self.clear)
        self.pushButton_CE.clicked.connect(self.clear_entry)
        """self.pushButton_Devide.clicked.connect(self.devide)
        self.pushButton_MC.clicked.connect(self.memory_clear)
        self.pushButton_MR.clicked.connect(self.memory_recall)
        self.pushButton_MS.clicked.connect(self.memory_store)
        self.pushButton_M_plus.clicked.connect(self.memory_plus)
        self.pushButton_M_minus.clicked.connect(self.memory_minus)
        self.pushButton_backspace.clicked.connect(self.entry_del_last)
        self.pushButton_change_sign.clicked.connect(self.change_sign)
        self.pushButton_decimal.clicked.connect(self.decimal)
        self.pushButton_equalls.clicked.connect(self.equalls)
        self.pushButton_minus.clicked.connect(self.minus)
        self.pushButton_multiply.clicked.connect(self.change_sign)
        self.pushButton_percent.clicked.connect(self.decimal)
        self.pushButton_plus.clicked.connect(self.equalls)
        self.pushButton_sqr_root.clicked.connect(self.minus)
"""

    def zero(self):
        if self.entry_value == "0":
            pass
        else:
            try:
                self.entry_value += "0"
                self.lcdNumber_entry.display(float(self.entry_value))
                print(self.entry_value)
            except Exception as e:
                print(e)

    def one(self):
        try:
            self.entry_value += "1"
            self.lcdNumber_entry.display(float(self.entry_value))
            print(self.entry_value)
        except Exception as e:
            print(e)

    def two(self):
        try:
            self.entry_value += "2"
            self.lcdNumber_entry.display(float(self.entry_value))
            print(self.entry_value)
        except Exception as e:
            print(e)

    def three(self):
        try:
            self.entry_value += "3"
            self.lcdNumber_entry.display(float(self.entry_value))
            print(self.entry_value)
        except Exception as e:
            print(e)

    def four(self):
        try:
            self.entry_value += "4"
            self.lcdNumber_entry.display(float(self.entry_value))
            print(self.entry_value)
        except Exception as e:
            print(e)

    def five(self):
        try:
            self.entry_value += "5"
            self.lcdNumber_entry.display(float(self.entry_value))
            print(self.entry_value)
        except Exception as e:
            print(e)

    def six(self):
        try:
            self.entry_value += "6"
            self.lcdNumber_entry.display(float(self.entry_value))
            print(self.entry_value)
        except Exception as e:
            print(e)

    def seven(self):
        try:
            self.entry_value += "7"
            self.lcdNumber_entry.display(float(self.entry_value))
            print(self.entry_value)
        except Exception as e:
            print(e)

    def eight(self):
        try:
            self.entry_value += "8"
            self.lcdNumber_entry.display(float(self.entry_value))
            print(self.entry_value)
        except Exception as e:
            print(e)

    def nine(self):
        try:
            self.entry_value += "9"
            self.lcdNumber_entry.display(float(self.entry_value))
            print(self.entry_value)
        except Exception as e:
            print(e)

    def dot (self):
        if "." not in self.entry_value:
            try:
                self.entry_value += "."
                self.lcdNumber_entry.display(float(self.entry_value))
                print(self.entry_value)
            except Exception as e:
                print(e)
        else:
            pass

    def clear (self):
        self.entry_value = "0"
        self.current_value = "0"
        self.lcdNumber_entry.display(float(self.entry_value))
        print(self.entry_value)

    def clear_entry (self):
        self.entry_value = "0"
        self.lcdNumber_entry.display(float(self.entry_value))
        print(self.entry_value)

    def devide(self):
        self.current_value = self.entry_value
        pass



app = QApplication(sys.argv)
win = Widget()
win.show()
sys.exit(app.exec())