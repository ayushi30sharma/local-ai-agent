from langchain.tools import tool

@tool
def calculator(expression: str) -> str:
    """Evaluate basic math expressions."""
    try:
        return str(eval(expression))
    except Exception:
        return "Invalid expression."