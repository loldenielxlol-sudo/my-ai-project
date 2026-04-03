import tkinter as tk
from tkinter import messagebox
import math

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Калькулятор")
        self.root.geometry("400x600")
        self.root.resizable(False, False)
        self.root.configure(bg='#2c3e50')
        
        # Переменные для хранения данных
        self.current_input = ""
        self.result_var = tk.StringVar()
        self.result_var.set("0")
        
        # Создание интерфейса
        self.create_display()
        self.create_buttons()
        
        # Привязка клавиатуры
        self.bind_keyboard()
    
    def create_display(self):
        # Фрейм для дисплея
        display_frame = tk.Frame(self.root, bg='#2c3e50', height=150)
        display_frame.pack(fill=tk.BOTH, padx=10, pady=20)
        
        # Поле ввода/вывода
        display = tk.Entry(
            display_frame,
            textvariable=self.result_var,
            font=('Arial', 24, 'bold'),
            bg='#ecf0f1',
            fg='#2c3e50',
            bd=10,
            relief=tk.FLAT,
            justify='right',
            state='readonly'
        )
        display.pack(fill=tk.BOTH, ipady=15)
    
    def create_buttons(self):
        # Создание кнопок
        buttons_frame = tk.Frame(self.root, bg='#2c3e50')
        buttons_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Определение кнопок
        buttons = [
            ('C', 1, 0, '#e74c3c'), ('±', 1, 1, '#3498db'), ('%', 1, 2, '#3498db'), ('÷', 1, 3, '#e67e22'),
            ('7', 2, 0, '#34495e'), ('8', 2, 1, '#34495e'), ('9', 2, 2, '#34495e'), ('×', 2, 3, '#e67e22'),
            ('4', 3, 0, '#34495e'), ('5', 3, 1, '#34495e'), ('6', 3, 2, '#34495e'), ('-', 3, 3, '#e67e22'),
            ('1', 4, 0, '#34495e'), ('2', 4, 1, '#34495e'), ('3', 4, 2, '#34495e'), ('+', 4, 3, '#e67e22'),
            ('0', 5, 0, '#34495e'), ('.', 5, 1, '#34495e'), ('=', 5, 2, '#27ae60')
        ]
        
        # Создание кнопок
        for button in buttons:
            text, row, col, color = button
            if text == '=':
                btn = tk.Button(
                    buttons_frame,
                    text=text,
                    font=('Arial', 18, 'bold'),
                    bg=color,
                    fg='white',
                    bd=0,
                    relief=tk.FLAT,
                    command=lambda t=text: self.button_click(t)
                )
                btn.grid(row=row, column=col, columnspan=2, sticky='nsew', padx=5, pady=5)
            else:
                btn = tk.Button(
                    buttons_frame,
                    text=text,
                    font=('Arial', 18, 'bold'),
                    bg=color,
                    fg='white',
                    bd=0,
                    relief=tk.FLAT,
                    command=lambda t=text: self.button_click(t)
                )
                btn.grid(row=row, column=col, sticky='nsew', padx=5, pady=5)
        
        # Настройка весов строк и столбцов
        for i in range(6):
            buttons_frame.grid_rowconfigure(i, weight=1)
        for i in range(4):
            buttons_frame.grid_columnconfigure(i, weight=1)
    
    def bind_keyboard(self):
        # Привязка клавиш
        self.root.bind('<Key>', self.key_press)
        self.root.bind('<Return>', lambda e: self.calculate())
        self.root.bind('<BackSpace>', lambda e: self.backspace())
        self.root.bind('<Escape>', lambda e: self.clear())
    
    def key_press(self, event):
        key = event.char
        if key.isdigit() or key in '+-*/.%':
            self.button_click(key)
        elif key == '\r':  # Enter
            self.calculate()
    
    def button_click(self, value):
        if value == 'C':
            self.clear()
        elif value == '=':
            self.calculate()
        elif value == '±':
            self.negate()
        elif value == '%':
            self.percentage()
        else:
            self.add_to_input(value)
    
    def add_to_input(self, value):
        if self.result_var.get() == "Error":
            self.clear()
        
        # Замена операторов для отображения
        display_value = value
        if value == '×':
            display_value = '*'
        elif value == '÷':
            display_value = '/'
        
        self.current_input += display_value
        self.result_var.set(self.current_input)
    
    def clear(self):
        self.current_input = ""
        self.result_var.set("0")
    
    def backspace(self):
        self.current_input = self.current_input[:-1]
        if self.current_input:
            self.result_var.set(self.current_input)
        else:
            self.result_var.set("0")
    
    def negate(self):
        if self.current_input:
            if self.current_input[0] == '-':
                self.current_input = self.current_input[1:]
            else:
                self.current_input = '-' + self.current_input
            self.result_var.set(self.current_input)
    
    def percentage(self):
        try:
            value = eval(self.current_input)
            result = value / 100
            self.current_input = str(result)
            self.result_var.set(self.current_input)
        except:
            self.result_var.set("Error")
            self.current_input = ""
    
    def calculate(self):
        try:
            # Замена символов для вычисления
            expression = self.current_input
            expression = expression.replace('×', '*')
            expression = expression.replace('÷', '/')
            
            # Вычисление
            result = eval(expression)
            
            # Округление для красоты
            if isinstance(result, float) and result.is_integer():
                result = int(result)
            elif isinstance(result, float):
                result = round(result, 10)
            
            self.current_input = str(result)
            self.result_var.set(self.current_input)
        except ZeroDivisionError:
            self.result_var.set("Error: Division by zero")
            self.current_input = ""
        except:
            self.result_var.set("Error")
            self.current_input = ""

# Запуск приложения
if __name__ == "__main__":
    root = tk.Tk()
    calc = Calculator(root)
    root.mainloop()
