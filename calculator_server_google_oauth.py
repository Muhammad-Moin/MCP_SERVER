import os
import re
from fastmcp import FastMCP
from fastmcp.server.auth.providers.google import GoogleProvider
from dotenv import load_dotenv

load_dotenv()

GOOGLE_CLIENT_ID = os.getenv("GOOGLE_CLIENT_ID")
GOOGLE_CLIENT_SECRET = os.getenv("GOOGLE_CLIENT_SECRET")
SERVER_BASE_URL = os.getenv("SERVER_BASE_URL", "http://localhost:8000")

if not GOOGLE_CLIENT_ID or not GOOGLE_CLIENT_SECRET:
    print("ERROR: Missing GOOGLE_CLIENT_ID or GOOGLE_CLIENT_SECRET in .env file")
    exit(1)

auth = GoogleProvider(
    client_id=GOOGLE_CLIENT_ID,
    client_secret=GOOGLE_CLIENT_SECRET,
    base_url=SERVER_BASE_URL,
    required_scopes=["openid", "https://www.googleapis.com/auth/userinfo.email"],
)

mcp = FastMCP("Calculator Server", auth=auth)


@mcp.tool()
def add(a: float, b: float) -> float:
    """Add two numbers together."""
    return a + b


@mcp.tool()
def subtract(a: float, b: float) -> float:
    """Subtract the second number from the first number."""
    return a - b


@mcp.tool()
def multiply(a: float, b: float) -> float:
    """Multiply two numbers together."""
    return a * b


@mcp.tool()
def divide(a: float, b: float) -> float:
    """Divide the first number by the second number."""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


@mcp.tool()
def power(base: float, exponent: float) -> float:
    """Raise a number to a power."""
    return base ** exponent


@mcp.tool()
def modulo(a: float, b: float) -> float:
    """Calculate the remainder of division."""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a % b


@mcp.tool()
def square_root(n: float) -> float:
    """Calculate the square root of a number."""
    if n < 0:
        raise ValueError("Cannot calculate square root of a negative number")
    return n ** 0.5


@mcp.tool()
def evaluate_expression(expression: str) -> float:
    """Evaluate a mathematical expression safely."""
    expression = expression.replace(" ", "")
    if not re.match(r'^[0-9+\-*/().**.\s]+$', expression):
        raise ValueError("Invalid characters in expression")
    if expression.count('(') != expression.count(')'):
        raise ValueError("Unbalanced parentheses")
    try:
        result = eval(expression, {"__builtins__": {}})
        if not isinstance(result, (int, float)):
            raise ValueError("Expression did not evaluate to a number")
        return float(result)
    except ZeroDivisionError:
        raise ValueError("Division by zero")
    except SyntaxError:
        raise ValueError("Invalid syntax")
    except Exception as e:
        raise ValueError(f"Error: {str(e)}")


@mcp.tool()
def calculate_percentage(value: float, percentage: float) -> float:
    """Calculate a percentage of a value."""
    return (value * percentage) / 100


@mcp.tool()
def average(numbers: list[float]) -> float:
    """Calculate the average of a list of numbers."""
    if not numbers:
        raise ValueError("Cannot calculate average of empty list")
    return sum(numbers) / len(numbers)


if __name__ == "__main__":
    mcp.run(transport="http", port=8000, host="0.0.0.0")
