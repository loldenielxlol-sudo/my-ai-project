"""
Calculator UI Module
===================
Tkinter-based graphical user interface for the calculator.
Handles all UI-related functionality independently of calculation logic.
"""

import tkinter as tk
from calculator_engine import CalculatorEngine


class CalculatorUI:
    """
    Graphical user interface for the calculator.
    Uses CalculatorEngine for all mathematical operations.
    """

    def __init__(self, master: tk.Tk, engine: CalculatorEngine):
        """
        Initialize the calculator UI.

        Args:
            master: Tkinter root window
            engine: CalculatorEngine instance for calculations
        """
        self.master = master
        self.engine = engine

        # Configure the main window
        master.title("Калькулятор")
        master.geometry("300x420")

        # Create display variable and widget
        self.result_var = tk.StringVar()
        self.result_var.set(self.engine.get_display_value())

        self._create_display()
        self._create_buttons()
        self._configure_grid()
        self._apply_theme()

    def _create_display(self) -> None:
        """Create and place the display widget."""
        self.display = tk.Entry(
            self.master,
            textvariable=self.result_var,
            font=("Arial", 24),
            bd=10,
            insertwidth=2,
            width=14,
            borderwidth=4,
            justify="right",
            state="readonly",
        )
        self.display.grid(row=0, column=0, columnspan=4, pady=10)

    def _create_buttons(self) -> None:
        """Create all calculator buttons."""
        self.button_widgets = {}

        buttons = [
            ("7", 1, 0, "digit"),
            ("8", 1, 1, "digit"),
            ("9", 1, 2, "digit"),
            ("/", 1, 3, "operator"),
            ("4", 2, 0, "digit"),
            ("5", 2, 1, "digit"),
            ("6", 2, 2, "digit"),
            ("*", 2, 3, "operator"),
            ("1", 3, 0, "digit"),
            ("2", 3, 1, "digit"),
            ("3", 3, 2, "digit"),
            ("-", 3, 3, "operator"),
            ("C", 4, 0, "clear"),
            ("0", 4, 1, "digit"),
            ("=", 4, 2, "equals"),
            ("+", 4, 3, "operator"),
        ]

        for text, row, col, btn_type in buttons:
            self._create_button(text, row, col, btn_type)

    def _create_button(self, text: str, row: int, col: int, btn_type: str) -> None:
        """
        Create a single button with appropriate styling.

        Args:
            text: Button label
            row: Grid row position
            col: Grid column position
            btn_type: Type of button ('digit', 'operator', 'equals', 'clear')
        """
        button = tk.Button(
            self.master,
            text=text,
            padx=20,
            pady=20,
            font=("Arial", 18),
            command=lambda: self._on_button_click(text),
        )
        button.grid(row=row, column=col, sticky="nsew")
        self.button_widgets[text] = {"button": button, "type": btn_type}

    def _configure_grid(self) -> None:
        """Configure grid weights for responsive layout."""
        for i in range(4):
            self.master.grid_columnconfigure(i, weight=1)
        for i in range(1, 5):
            self.master.grid_rowconfigure(i, weight=1)

    def _apply_theme(self) -> None:
        """Apply the light theme to all widgets."""
        self.master.configure(bg="#f0f0f0")
        self.display.configure(
            bg="#ffffff",
            fg="#000000",
            disabledbackground="#ffffff",
            disabledforeground="#000000",
        )

        for text, widget_info in self.button_widgets.items():
            btn = widget_info["button"]
            btn_type = widget_info["type"]

            if btn_type == "operator":
                btn.configure(
                    bg="#ff9500",
                    fg="#ffffff",
                    activebackground="#e08600",
                    activeforeground="#ffffff",
                )
            elif btn_type == "equals":
                btn.configure(
                    bg="#007aff",
                    fg="#ffffff",
                    activebackground="#0062cc",
                    activeforeground="#ffffff",
                )
            elif btn_type == "clear":
                btn.configure(
                    bg="#ff3b30",
                    fg="#ffffff",
                    activebackground="#d62c24",
                    activeforeground="#ffffff",
                )
            else:
                btn.configure(
                    bg="#e0e0e0",
                    fg="#000000",
                    activebackground="#d0d0d0",
                    activeforeground="#000000",
                )

    def _on_button_click(self, char: str) -> None:
        """
        Handle button click events.
        Delegates logic to CalculatorEngine.

        Args:
            char: Character representing the pressed button
        """
        self.display.configure(state="normal")
        if char == "C":
            self.engine.clear()
        elif char == "=":
            result = self.engine.calculate()
            self.result_var.set(result)
            self.display.configure(state="readonly")
            return
        else:
            self.engine.input_digit(char)

        self.result_var.set(self.engine.get_display_value())
        self.display.configure(state="readonly")

    def update_display(self) -> None:
        """Manually refresh the display from engine state."""
        self.display.configure(state="normal")
        self.result_var.set(self.engine.get_display_value())
        self.display.configure(state="readonly")
