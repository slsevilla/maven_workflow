from langchain_core.tools import tool
from datetime import datetime

@tool
def current_datetime(_: str = "") -> str:
    """Return the current date and time."""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
