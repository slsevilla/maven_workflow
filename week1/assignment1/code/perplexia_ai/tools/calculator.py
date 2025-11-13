import re
from typing import Union
from langchain_core.tools import tool  # ✅ ADD THIS IMPORT

class Calculator:
    """A simple calculator tool for evaluating basic arithmetic expressions."""
    
    @staticmethod
    def evaluate_expression(expression: str) -> Union[float, str]:
        """Evaluate a basic arithmetic expression.
        
        Supports only basic arithmetic operations (+, -, *, /) and parentheses.
        Returns an error message if the expression is invalid or cannot be 
        evaluated safely.
        """
        try:
            expression = expression.strip()
            if not re.match(r'^[\d\s\+\-\*\/\(\)\.]*$', expression):
                return "Error: Invalid characters in expression"
            result = eval(expression, {"__builtins__": {}})
            return float(result)
        except ZeroDivisionError:
            return "Error: Division by zero"
        except (SyntaxError, TypeError, NameError):
            return "Error: Invalid expression"
        except Exception as e:
            return f"Error: {str(e)}"

# ✅ ADD THIS TOOL WRAPPER BELOW YOUR CLASS
@tool
def calculator_tool(expression: str) -> str:
    """Evaluate a basic arithmetic expression like '5 + 3 * (2 + 1)'."""
    return str(Calculator.evaluate_expression(expression))
