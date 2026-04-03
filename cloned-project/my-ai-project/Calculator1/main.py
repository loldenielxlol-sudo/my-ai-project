"""
Calculator Application
=======================
Main entry point for the calculator application.
Wires together the calculator engine and UI components.
"""

import tkinter as tk
from calculator_engine import CalculatorEngine
from calculator_ui import CalculatorUI


def main():
    """
    Initialize and run the calculator application.
    """
    # Create the tkinter root window
    root = tk.Tk()
    
    # Create the calculator engine (business logic)
    engine = CalculatorEngine()
    
    # Create the UI and pass the engine to it
    app = CalculatorUI(root, engine)
    
    # Start the tkinter event loop
    root.mainloop()


if __name__ == "__main__":
    main()
