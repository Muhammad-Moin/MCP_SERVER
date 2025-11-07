"""
FastMCP Calculator Server

A Model Context Protocol server that provides calculator functionality
including basic arithmetic operations and expression evaluation.
"""

from fastmcp import FastMCP
import operator
import re

# Initialize the FastMCP server
mcp = FastMCP("Calculator Server")


@mcp.tool()
def add(a: float, b: float) -> float:
    """
    Add two numbers together.

    Args:
        a: First number
        b: Second number

    Returns:
        The sum of a and b

    Example:
        add(5, 3) returns 8
    """
    return a + b


@mcp.tool()
def subtract(a: float, b: float) -> float:
    """
    Subtract the second number from the first number.

    Args:
        a: Number to subtract from
        b: Number to subtract

    Returns:
        The difference (a - b)

    Example:
        subtract(10, 3) returns 7
    """
    return a - b


@mcp.tool()
def multiply(a: float, b: float) -> float:
    """
    Multiply two numbers together.

    Args:
        a: First number
        b: Second number

    Returns:
        The product of a and b

    Example:
        multiply(4, 5) returns 20
    """
    return a * b


@mcp.tool()
def divide(a: float, b: float) -> float:
    """
    Divide the first number by the second number.

    Args:
        a: Numerator (number to be divided)
        b: Denominator (number to divide by)

    Returns:
        The quotient (a / b)

    Raises:
        ValueError: If attempting to divide by zero

    Example:
        divide(20, 4) returns 5.0
    """
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


@mcp.tool()
def power(base: float, exponent: float) -> float:
    """
    Raise a number to a power.

    Args:
        base: The base number
        exponent: The exponent to raise the base to

    Returns:
        base raised to the power of exponent

    Example:
        power(2, 3) returns 8.0
    """
    return base ** exponent


@mcp.tool()
def modulo(a: float, b: float) -> float:
    """
    Calculate the remainder of division.

    Args:
        a: Dividend
        b: Divisor

    Returns:
        The remainder of a divided by b

    Raises:
        ValueError: If attempting to divide by zero

    Example:
        modulo(10, 3) returns 1.0
    """
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a % b


@mcp.tool()
def square_root(n: float) -> float:
    """
    Calculate the square root of a number.

    Args:
        n: The number to find the square root of

    Returns:
        The square root of n

    Raises:
        ValueError: If n is negative

    Example:
        square_root(16) returns 4.0
    """
    if n < 0:
        raise ValueError("Cannot calculate square root of a negative number")
    return n ** 0.5


@mcp.tool()
def evaluate_expression(expression: str) -> float:
    """
    Evaluate a mathematical expression safely.

    Supports basic arithmetic operators: +, -, *, /, **, (), and common functions.

    Args:
        expression: A string containing a mathematical expression

    Returns:
        The result of evaluating the expression

    Raises:
        ValueError: If the expression is invalid or contains unsafe operations

    Examples:
        evaluate_expression("2 + 3 * 4") returns 14.0
        evaluate_expression("(10 + 5) / 3") returns 5.0
        evaluate_expression("2 ** 3") returns 8.0
    """
    # Remove whitespace
    expression = expression.replace(" ", "")

    # Validate expression - only allow numbers, operators, parentheses, and decimal points
    if not re.match(r'^[0-9+\-*/().**.\s]+$', expression):
        raise ValueError("Expression contains invalid characters. Only numbers and operators (+, -, *, /, **, ()) are allowed.")

    # Check for balanced parentheses
    if expression.count('(') != expression.count(')'):
        raise ValueError("Unbalanced parentheses in expression")

    try:
        # Use eval with restricted namespace for safety
        # Only allow basic math operations
        allowed_names = {
            "__builtins__": {},
        }
        result = eval(expression, allowed_names)

        # Ensure result is a number
        if not isinstance(result, (int, float)):
            raise ValueError("Expression did not evaluate to a number")

        return float(result)
    except ZeroDivisionError:
        raise ValueError("Division by zero in expression")
    except SyntaxError:
        raise ValueError("Invalid syntax in expression")
    except Exception as e:
        raise ValueError(f"Error evaluating expression: {str(e)}")


@mcp.tool()
def calculate_percentage(value: float, percentage: float) -> float:
    """
    Calculate a percentage of a value.

    Args:
        value: The base value
        percentage: The percentage to calculate (e.g., 20 for 20%)

    Returns:
        The calculated percentage amount

    Example:
        calculate_percentage(100, 20) returns 20.0 (20% of 100)
    """
    return (value * percentage) / 100


@mcp.tool()
def average(numbers: list[float]) -> float:
    """
    Calculate the average (mean) of a list of numbers.

    Args:
        numbers: A list of numbers to average

    Returns:
        The average of all numbers

    Raises:
        ValueError: If the list is empty

    Example:
        average([1, 2, 3, 4, 5]) returns 3.0
    """
    if not numbers:
        raise ValueError("Cannot calculate average of empty list")
    return sum(numbers) / len(numbers)


# Run the server
if __name__ == "__main__":
    # Run with HTTP transport on port 8000
    # To run with stdio (for Claude Desktop direct connection), use: mcp.run()
    # To run with HTTP (for remote access), use the line below:
    mcp.run(transport="http", port=8000, host="0.0.0.0")
