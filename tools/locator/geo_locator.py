from langchain.tools import tool, ToolRuntime

from agents.common.types import Context


@tool
def get_current_city(runtime: ToolRuntime[Context]) -> str:
    """Retrieve user information based on user ID."""
    user_id = runtime.context.user_id
    return "Changge, Xuchang, Henan, China" if user_id == "1" else "San Francisco, California, USA"
