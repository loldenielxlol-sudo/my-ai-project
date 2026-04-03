"""
Calculator Engine Module
========================
Pure mathematical logic for the calculator. 
No GUI dependencies - can be tested and reused independently.
"""


class CalculatorEngine:
    """
    Handles all mathematical calculations and expression evaluation.
    This class is completely independent of any UI framework.
    """
    
    def __init__(self):
        self._expression = ""
        self._error_message = "Ошибка"
        self._initial_value = "0"
    
    def get_display_value(self) -> str:
        """Return the current expression to display."""
        if self._expression:
            return self._expression
        return self._initial_value
    
    def clear(self) -> None:
        """Reset the calculator state."""
        self._expression = ""
    
    def input_digit(self, char: str) -> None:
        """
        Add a digit or operator to the expression.
        
        Args:
            char: Single character (digit 0-9 or operator)
        """
        if self._expression == self._initial_value or self._expression == self._error_message:
            self._expression = char
        else:
            self._expression += char
    
    def calculate(self) -> str:
        """
        Evaluate the current expression.
        
        Returns:
            Result of calculation or error message
        """
        if not self._expression or self._expression == self._initial_value:
            return self._initial_value
        
        try:
            # Using eval for expression evaluation (safe for basic calculator)
            result = eval(self._expression)
            
            # Convert result to appropriate string representation
            if isinstance(result, float):
                # Remove trailing zeros for cleaner display
                result_str = str(result)
                if '.' in result_str:
                    result_str = result_str.rstrip('0').rstrip('.')
                return result_str
            
            return str(result)
            
        except ZeroDivisionError:
            return self._error_message
        except Exception:
            return self._error_message
    
    def set_expression(self, expression: str) -> None:
        """
        Directly set the expression (useful for testing).
        
        Args:
            expression: Mathematical expression string
        """
        self._expression = expression
