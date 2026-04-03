import tkinter as tk
from tkinter import ttk
import re

class SafeCalculator:
    def evaluate(self, expr):
        expr = expr.replace("×", "*").replace("÷", "/")
        expr = re.sub(r'[^0-9+\-*/().]', '', expr)
        
        if not expr or expr in "()":
            return None
            
        try:
            result = self._parse_expression(expr)
            if result is None:
                return None
            if isinstance(result, float) and result.is_integer():
                return int(result)
            return round(result, 10)
        except:
            return None
    
    def _parse_expression(self, expr):
        expr = expr.strip()
        if not expr:
            return None
        
        tokens = self._tokenize(expr)
        if tokens is None:
            return None
        
        return self._evaluate_tokens(tokens)
    
    def _tokenize(self, expr):
        tokens = []
        i = 0
        while i < len(expr):
            if expr[i].isdigit() or expr[i] == '.':
                num = ""
                while i < len(expr) and (expr[i].isdigit() or expr[i] == '.'):
                    num += expr[i]
                    i += 1
                if num == '.' or num.endswith('.'):
                    return None
                tokens.append(('NUM', float(num)))
            elif expr[i] in '+-*/()':
                tokens.append(('OP', expr[i]))
                i += 1
            elif expr[i] == '-' and (not tokens or tokens[-1][0] == 'OP'):
                num = "-"
                i += 1
                while i < len(expr) and (expr[i].isdigit() or expr[i] == '.'):
                    num += expr[i]
                    i += 1
                if num == "-" or num == "-.":
                    return None
                tokens.append(('NUM', float(num)))
            else:
                i += 1
        return tokens
    
    def _evaluate_tokens(self, tokens):
        return self._parse_add_sub(tokens, 0)[0]
    
    def _parse_add_sub(self, tokens, pos):
        left, pos = self._parse_mul_div(tokens, pos)
        
        while pos < len(tokens) and tokens[pos][0] == 'OP' and tokens[pos][1] in '+-':
            op = tokens[pos][1]
            right, pos = self._parse_mul_div(tokens, pos + 1)
            if op == '+':
                left = left + right
            else:
                left = left - right
        
        return left, pos
    
    def _parse_mul_div(self, tokens, pos):
        left, pos = self._parse_unary(tokens, pos)
        
        while pos < len(tokens) and tokens[pos][0] == 'OP' and tokens[pos][1] in '*/':
            op = tokens[pos][1]
            right, pos = self._parse_unary(tokens, pos + 1)
            if op == '*':
                left = left * right
            else:
                if right == 0:
                    raise ZeroDivisionError
                left = left / right
        
        return left, pos
    
    def _parse_unary(self, tokens, pos):
        if pos < len(tokens) and tokens[pos][0] == 'OP' and tokens[pos][1] == '-':
            val, pos = self._parse_primary(tokens, pos + 1)
            return -val, pos
        return self._parse_primary(tokens, pos)
    
    def _parse_primary(self, tokens, pos):
        if pos >= len(tokens):
            return 0, pos
        
        if tokens[pos][0] == 'OP' and tokens[pos][1] == '(':
            val, pos = self._parse_add_sub(tokens, pos + 1)
            if pos < len(tokens) and tokens[pos][0] == 'OP' and tokens[pos][1] == ')':
                return val, pos + 1
            return val, pos
        
        if tokens[pos][0] == 'NUM':
            return tokens[pos][1], pos + 1
        
        return 0, pos


class Calculator:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("Calculator")
        self.window.geometry("500x580")
        self.window.resizable(False, False)
        
        self.is_dark_theme = True
        self.calculator = SafeCalculator()
        self.history = []
        self.expression = ""
        self.input_text = tk.StringVar()
        self.is_result_shown = False
        self.history_visible = False
        
        self.themes = {
            True: {
                "bg": "#1a1a2e",
                "display_bg": "#16213e",
                "display_fg": "#eaeaea",
                "btn_digit": "#2c3e50",
                "btn_operator": "#f39c12",
                "btn_function": "#7f8c8d",
                "btn_action": "#e74c3c",
                "btn_equals": "#27ae60",
                "text": "white",
                "history_bg": "#16213e",
                "history_fg": "#eaeaea",
                "settings_btn": "#3d5a80",
                "settings_hover": "#4a6fa5",
            },
            False: {
                "bg": "#e8e8e8",
                "display_bg": "#ffffff",
                "display_fg": "#1a1a1a",
                "btn_digit": "#ffffff",
                "btn_operator": "#ff9500",
                "btn_function": "#d4d4d4",
                "btn_action": "#ff3b30",
                "btn_equals": "#34c759",
                "text": "#1a1a1a",
                "history_bg": "#ffffff",
                "history_fg": "#1a1a1a",
                "settings_btn": "#007aff",
                "settings_hover": "#0056b3",
            }
        }
        
        self.current_theme = self.themes[self.is_dark_theme]
        
        self.create_widgets()
        self.apply_theme()
        self.window.bind('<Key>', self.on_key_press)
        self.window.focus_force()
    
    def create_widgets(self):
        self.main_frame = tk.Frame(self.window, bg=self.current_theme["bg"])
        self.main_frame.pack(fill="both", expand=True)
        
        self.top_frame = tk.Frame(self.main_frame, bg=self.current_theme["bg"])
        self.top_frame.pack(fill="x", padx=10, pady=(10, 5))
        
        spacer_left = tk.Frame(self.top_frame, width=80, bg=self.current_theme["bg"])
        spacer_left.pack(side="left")
        
        self.settings_frame = tk.Frame(self.top_frame, bg=self.current_theme["settings_btn"], relief="flat", bd=0)
        self.settings_frame.pack(side="left")
        
        self.theme_btn = tk.Button(
            self.settings_frame,
            text="🌙",
            font=("Arial", 14),
            bg=self.current_theme["settings_btn"],
            fg="white",
            bd=0,
            padx=12,
            pady=6,
            command=self.toggle_theme,
            cursor="hand2"
        )
        self.theme_btn.pack(side="left")
        
        self.theme_btn.bind("<Enter>", lambda e: self.theme_btn.configure(bg=self.current_theme["settings_hover"]))
        self.theme_btn.bind("<Leave>", lambda e: self.theme_btn.configure(bg=self.current_theme["settings_btn"]))
        
        sep = tk.Frame(self.settings_frame, width=1, bg="white")
        sep.pack(side="left", fill="y", padx=4, pady=4)
        
        self.history_btn = tk.Button(
            self.settings_frame,
            text="📜",
            font=("Arial", 14),
            bg=self.current_theme["settings_btn"],
            fg="white",
            bd=0,
            padx=12,
            pady=6,
            command=self.toggle_history,
            cursor="hand2"
        )
        self.history_btn.pack(side="left")
        
        self.history_btn.bind("<Enter>", lambda e: self.history_btn.configure(bg=self.current_theme["settings_hover"]))
        self.history_btn.bind("<Leave>", lambda e: self.history_btn.configure(bg=self.current_theme["settings_btn"]))
        
        spacer_right = tk.Frame(self.top_frame, width=80, bg=self.current_theme["bg"])
        spacer_right.pack(side="right")
        
        self.history_container = tk.Frame(self.main_frame, bg=self.current_theme["bg"], height=0)
        self.history_container.pack(fill="x", padx=10, pady=(0, 5))
        self.history_container.pack_propagate(False)
        
        self.history_panel = tk.Frame(self.history_container, bg=self.current_theme["history_bg"], relief="solid", bd=1, height=120)
        
        history_header = tk.Frame(self.history_panel, bg=self.current_theme["history_bg"])
        history_header.pack(fill="x", padx=10, pady=(8, 0))
        
        tk.Label(
            history_header,
            text="История",
            font=("Arial", 11, "bold"),
            bg=self.current_theme["history_bg"],
            fg=self.current_theme["history_fg"]
        ).pack(side="left")
        
        tk.Button(
            history_header,
            text="✕",
            font=("Arial", 10),
            bg=self.current_theme["history_bg"],
            fg=self.current_theme["history_fg"],
            bd=0,
            command=self.clear_history,
            cursor="hand2"
        ).pack(side="right")
        
        self.history_listbox = tk.Listbox(
            self.history_panel,
            font=("Arial", 10),
            bg=self.current_theme["history_bg"],
            fg=self.current_theme["history_fg"],
            bd=0,
            height=5,
            selectmode="single",
            highlightthickness=0,
            selectbackground=self.current_theme["settings_btn"],
            selectforeground="white"
        )
        self.history_listbox.pack(fill="x", padx=10, pady=8)
        self.history_listbox.bind('<Double-Button-1>', self.on_history_select)
        
        self.display_frame = tk.Frame(self.main_frame, bg=self.current_theme["bg"], height=90)
        self.display_frame.pack(fill="both", padx=10, pady=(5, 10))
        
        self.display = tk.Entry(
            self.display_frame,
            textvariable=self.input_text,
            font=("Arial", 36, "bold"),
            bg=self.current_theme["display_bg"],
            fg=self.current_theme["display_fg"],
            bd=0,
            insertbackground=self.current_theme["display_fg"],
            justify="right"
        )
        self.display.pack(fill="both", expand=True, ipady=20)
        
        button_frame = tk.Frame(self.main_frame, bg=self.current_theme["bg"])
        button_frame.pack(fill="both", expand=True, padx=10, pady=(0, 10))
        
        buttons = [
            ("C", 0, 0, "function"), ("(", 0, 1, "function"), (")", 0, 2, "function"), ("÷", 0, 3, "operator"),
            ("7", 1, 0, "digit"), ("8", 1, 1, "digit"), ("9", 1, 2, "digit"), ("×", 1, 3, "operator"),
            ("4", 2, 0, "digit"), ("5", 2, 1, "digit"), ("6", 2, 2, "digit"), ("-", 2, 3, "operator"),
            ("1", 3, 0, "digit"), ("2", 3, 1, "digit"), ("3", 3, 2, "digit"), ("+", 3, 3, "operator"),
            ("0", 4, 0, "digit"), (".", 4, 1, "digit"), ("⌫", 4, 2, "function"), ("=", 4, 3, "equals"),
        ]
        
        self.buttons = {}
        for (text, row, col, btn_type) in buttons:
            btn = tk.Button(
                button_frame,
                text=text,
                font=("Arial", 20, "bold"),
                bd=0,
                cursor="hand2",
                command=lambda t=text: self.on_click(t)
            )
            btn.grid(row=row, column=col, sticky="nsew", padx=3, pady=3, ipady=12)
            self.buttons[text] = btn
            
            if text == "0":
                btn.grid(columnspan=2)
        
        for i in range(5):
            button_frame.rowconfigure(i, weight=1)
        for i in range(4):
            button_frame.columnconfigure(i, weight=1)
    
    def apply_theme(self):
        theme = self.current_theme
        
        self.main_frame.configure(bg=theme["bg"])
        self.top_frame.configure(bg=theme["bg"])
        self.display_frame.configure(bg=theme["bg"])
        self.display.configure(bg=theme["display_bg"], fg=theme["display_fg"], insertbackground=theme["display_fg"])
        self.history_container.configure(bg=theme["bg"])
        
        self.theme_btn.configure(bg=theme["settings_btn"], fg="white")
        self.history_btn.configure(bg=theme["settings_btn"], fg="white")
        self.settings_frame.configure(bg=theme["settings_btn"])
        
        self.history_panel.configure(bg=theme["history_bg"])
        self.history_listbox.configure(bg=theme["history_bg"], fg=theme["history_fg"])
        
        for widget in self.history_panel.winfo_children():
            if hasattr(widget, 'configure'):
                try:
                    widget.configure(bg=theme["history_bg"])
                except:
                    pass
            for child in widget.winfo_children():
                if hasattr(child, 'configure'):
                    try:
                        child.configure(bg=theme["history_bg"], fg=theme["history_fg"])
                    except:
                        pass
        
        for btn in self.buttons.values():
            btn.configure(fg=theme["text"])
        
        for (text, row, col, btn_type) in [
            ("C", 0, 0, "function"), ("(", 0, 1, "function"), (")", 0, 2, "function"), ("÷", 0, 3, "operator"),
            ("7", 1, 0, "digit"), ("8", 1, 1, "digit"), ("9", 1, 2, "digit"), ("×", 1, 3, "operator"),
            ("4", 2, 0, "digit"), ("5", 2, 1, "digit"), ("6", 2, 2, "digit"), ("-", 2, 3, "operator"),
            ("1", 3, 0, "digit"), ("2", 3, 1, "digit"), ("3", 3, 2, "digit"), ("+", 3, 3, "operator"),
            ("0", 4, 0, "digit"), (".", 4, 1, "digit"), ("⌫", 4, 2, "function"), ("=", 4, 3, "equals"),
        ]:
            colors = {
                "digit": theme["btn_digit"],
                "operator": theme["btn_operator"],
                "function": theme["btn_function"],
                "equals": theme["btn_equals"]
            }
            self.buttons[text].configure(bg=colors[btn_type], activebackground=colors[btn_type])
    
    def toggle_theme(self):
        self.is_dark_theme = not self.is_dark_theme
        self.current_theme = self.themes[self.is_dark_theme]
        self.theme_btn.configure(text="☀️" if not self.is_dark_theme else "🌙")
        self.apply_theme()
    
    def toggle_history(self):
        self.history_visible = not self.history_visible
        if self.history_visible:
            self.history_container.configure(height=120)
            self.history_panel.pack(fill="both", expand=True)
        else:
            self.history_panel.pack_forget()
            self.history_container.configure(height=0)
    
    def clear_history(self):
        self.history = []
        self.history_listbox.delete(0, tk.END)
    
    def add_to_history(self, expr, result):
        entry = f"{expr} = {result}"
        self.history.insert(0, entry)
        if len(self.history) > 20:
            self.history.pop()
        self.history_listbox.delete(0, tk.END)
        for item in self.history:
            self.history_listbox.insert(tk.END, item)
    
    def on_history_select(self, event):
        selection = self.history_listbox.curselection()
        if selection:
            entry = self.history[selection[0]]
            expr = entry.split(" = ")[0]
            self.expression = expr.replace("×", "*").replace("÷", "/")
            self.expression = self.expression.replace("*", "×").replace("/", "÷")
            self.input_text.set(self.expression)
            self.is_result_shown = False
    
    def on_key_press(self, event):
        key_map = {
            '0': '0', '1': '1', '2': '2', '3': '3', '4': '4',
            '5': '5', '6': '6', '7': '7', '8': '8', '9': '9',
            '+': '+', '-': '-', '*': '×', '/': '÷',
            '.': '.', '(': '(', ')': ')',
        }
        
        if event.char in key_map:
            self.on_click(key_map[event.char])
        elif event.keysym == 'Return' or event.keysym == 'equal':
            self.on_click('=')
        elif event.keysym == 'BackSpace':
            self.on_click('⌫')
        elif event.keysym == 'Escape':
            self.on_click('C')
    
    def on_click(self, char):
        if char == "C":
            self.expression = ""
            self.input_text.set("")
            self.is_result_shown = False
        elif char == "⌫":
            if self.expression:
                self.expression = self.expression[:-1]
                self.input_text.set(self.expression)
                self.is_result_shown = False
        elif char == "=":
            if self.expression:
                result = self.calculator.evaluate(self.expression)
                if result is not None:
                    original_expr = self.expression
                    self.expression = str(result)
                    self.input_text.set(self.expression)
                    self.add_to_history(original_expr, self.expression)
                    self.is_result_shown = True
                else:
                    self.input_text.set("Error")
                    self.expression = ""
                    self.is_result_shown = False
        elif char == "(":
            if self.is_result_shown:
                self.expression = ""
                self.is_result_shown = False
            self.expression += "("
            self.input_text.set(self.expression)
        elif char == ")":
            open_count = self.expression.count("(")
            close_count = self.expression.count(")")
            if open_count > close_count:
                self.expression += ")"
                self.input_text.set(self.expression)
        elif char in "+-×÷":
            if self.is_result_shown:
                self.is_result_shown = False
            if self.expression and self.expression[-1] not in "+-×÷(":
                self.expression += char
                self.input_text.set(self.expression)
            elif self.expression and self.expression[-1] in "+-×÷":
                self.expression = self.expression[:-1] + char
                self.input_text.set(self.expression)
        elif char == ".":
            import re
            parts = re.split(r'[+\-*/()]', self.expression)
            if parts and "." not in parts[-1]:
                if not self.expression or self.expression[-1] in "+-×÷(":
                    self.expression += "0."
                else:
                    self.expression += "."
                self.input_text.set(self.expression)
            self.is_result_shown = False
        else:
            if self.is_result_shown:
                self.expression = ""
                self.is_result_shown = False
            self.expression += char
            self.input_text.set(self.expression)
    
    def run(self):
        self.window.mainloop()

if __name__ == "__main__":
    calc = Calculator()
    calc.run()
