import sys
from PyQt6.QtWidgets import QApplication, QWidget
from calc import Ui_Calculator


class Calculator(QWidget, Ui_Calculator):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        self.entry_value = "0"
        self.stored_value = "0"
        self.memory_value = "0"
        self.stored_operation = None
        self.last_operand = None
        self.waiting_for_operand = False

        self.connect_buttons()

    def connect_buttons(self):
        # Подключение цифровых кнопок через список
        # (хз почему так работает, но оно работает, подглядел у нейронки)
        buttons = [
            (self.pushButton_0, 0),
            (self.pushButton_1, 1),
            (self.pushButton_2, 2),
            (self.pushButton_3, 3),
            (self.pushButton_4, 4),
            (self.pushButton_5, 5),
            (self.pushButton_6, 6),
            (self.pushButton_7, 7),
            (self.pushButton_8, 8),
            (self.pushButton_9, 9)
        ]

        for button, digit in buttons:
            button.clicked.connect(self.make_digit_handler(digit))

        # Операции
        self.pushButton_plus.clicked.connect(lambda: self.set_operation('+'))
        self.pushButton_minus.clicked.connect(lambda: self.set_operation('-'))
        self.pushButton_multiply.clicked.connect(lambda: self.set_operation('*'))
        self.pushButton_Devide.clicked.connect(lambda: self.set_operation('/'))
        self.pushButton_equalls.clicked.connect(self.equals)
        self.pushButton_sqr_root.clicked.connect(self.sqr_root)
        self.pushButton_percent.clicked.connect(self.percent)
        self.pushButton_decimal.clicked.connect(self.decimal)

        # Другие кнопки
        self.pushButton_dot.clicked.connect(self.add_decimal)
        self.pushButton_C.clicked.connect(self.clear_all)
        self.pushButton_CE.clicked.connect(self.clear_entry)
        self.pushButton_backspace.clicked.connect(self.backspace)
        self.pushButton_change_sign.clicked.connect(self.change_sign)
        self.pushButton_MS.clicked.connect(self.memory_set)
        self.pushButton_MR.clicked.connect(self.memory_restore)
        self.pushButton_MC.clicked.connect(self.memory_clear)
        self.pushButton_M_plus.clicked.connect(self.memory_plus)
        self.pushButton_M_minus.clicked.connect(self.memory_minus)

    def make_digit_handler(self, digit):
        return lambda: self.input_digit(digit)

    def input_digit(self, digit):
        if self.waiting_for_operand:
            self.entry_value = "0"
            self.waiting_for_operand = False

        if self.entry_value == "0":
            self.entry_value = str(digit)
        else:
            self.entry_value += str(digit)

        self.update_display()

    def add_decimal(self):
        if '.' not in self.entry_value:
            if self.waiting_for_operand:
                self.entry_value = "0"
                self.waiting_for_operand = False
            self.entry_value += '.'
            self.update_display()

    def set_operation(self, operation):
        if not self.waiting_for_operand:
            self.calculate()

        self.stored_value = self.entry_value
        self.stored_operation = operation
        self.waiting_for_operand = True

        self.lcdNumber_entry.display(0)
        self.lcdNumber_total.display(float(self.stored_value))

    def calculate(self):
        if self.stored_operation and not self.waiting_for_operand:
            try:
                a = float(self.stored_value)
                b = float(self.entry_value)
                self.last_operand = b  # Сохраняем последний операнд

                if self.stored_operation == '+':
                    result = a + b
                elif self.stored_operation == '-':
                    result = a - b
                elif self.stored_operation == '*':
                    result = a * b
                elif self.stored_operation == '/':
                    result = a / b if b != 0 else float('nan')

                self.entry_value = str(result)
                self.stored_value = str(result)
                self.update_display()
                print(self.entry_value)
            except Exception as e:
                print(f"Error: {e}")
                self.clear_all()

    def equals(self):
        if not self.stored_operation:
            return

        if self.waiting_for_operand and self.last_operand is not None:
            # Повтор последней операции
            try:
                current = float(self.entry_value)
                last = float(self.last_operand)

                result = {
                    '+': current + last,
                    '-': current - last,
                    '*': current * last,
                    '/': current / last if last != 0 else float('nan')
                }.get(self.stored_operation)

                self.entry_value = str(result)
            except Exception as e:
                print(e)
        else:
            # Обычное вычисление
            self.calculate()

        self.update_display()
        self.waiting_for_operand = True
        self.lcdNumber_total.display(0)  #Чистим, чистим вилкой total после =

    def update_display(self):

        self.lcdNumber_entry.display(float(self.entry_value))
        if self.stored_operation and not self.waiting_for_operand:
            self.lcdNumber_total.display(float(self.stored_value))


    def clear_all(self):
        self.entry_value = "0"
        self.stored_value = "0"
        self.stored_operation = None
        self.last_operand = None
        self.waiting_for_operand = False
        self.update_display()
        self.lcdNumber_total.display(0)

    def clear_entry(self):
        self.entry_value = "0"
        self.update_display()

    def backspace(self):
        try:
            if self.entry_value[-2:] == ".0":
                self.entry_value = self.entry_value[:-2]
            self.entry_value = self.entry_value[:-1]
            if self.entry_value == "":
                self.entry_value = "0"
            self.update_display()
        except Exception as e:
            print(e)

    def change_sign(self):
        if self.entry_value[0] == "-":
            self.entry_value = self.entry_value[1:]
        else:
            self.entry_value = "-" + self.entry_value
        self.update_display()

    def sqr_root(self):
        self.entry_value = str(float(self.entry_value) ** 0.5)
        self.update_display()

    def percent(self):
        try:
            current = float(self.entry_value)
            if self.stored_operation and self.stored_value:
                stored = float(self.stored_value)
                if self.stored_operation in ('+', '-'):
                    self.entry_value = str(stored * (current / 100))
                elif self.stored_operation in ('*', '/'):
                    self.entry_value = str(current / 100)
            else:
                self.entry_value = str(current / 100)
            self.update_display()
        except Exception as e:
            print(e)

    def decimal(self):
        try:
            self.entry_value = str(1 / float(self.entry_value))
            self.update_display()
        except Exception as e:
            print(e)

    def memory_set(self):
        self.memory_value = self.entry_value
        self.lcdNumber_total_2.display(float(self.memory_value))

    def memory_restore(self):
        if self.memory_value == "0":
            pass
        else:
            self.entry_value = self.memory_value
            self.update_display()

    def memory_clear(self):
        self.memory_value = "0"
        self.lcdNumber_total_2.display(float(self.memory_value))

    def memory_plus(self):
        self.memory_value = float(self.memory_value) + float(self.entry_value)
        self.lcdNumber_total_2.display(float(self.memory_value))

    def memory_minus(self):
        self.memory_value = float(self.memory_value) - float(self.entry_value)
        self.lcdNumber_total_2.display(float(self.memory_value))



app = QApplication(sys.argv)
calc = Calculator()
calc.show()
sys.exit(app.exec())