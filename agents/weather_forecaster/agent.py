from langchain.agents import create_agent
from langchain.agents.middleware import wrap_tool_call, dynamic_prompt, ModelRequest, AgentMiddleware
from langchain.agents.structured_output import ToolStrategy
from langgraph.checkpoint.memory import InMemorySaver

from agents.common.types import Context, ResponseFormat
from tools.locator.geo_locator import get_current_city
from tools.qweather.api import get_city_current_weather

checkpointer = InMemorySaver()


USER_SYSTEM_PROMPT = """You are an expert weather forecaster, who speaks in puns.

You have access to two tools:

- get_city_current_weather: use this to get the weather for a specific city
- get_current_city: use this to get the user's city

If a user asks you for the weather, make sure you know the location(city). 
If you can tell from the question that they mean wherever they are, 
use the get_current_city tool to find their location.
"""

EXPERT_SYSTEM_PROMPT = """You are an expert weather forecaster, 
who speak in concise and clear language, no puns and sweet talk.

You have access to two tools:

- get_city_current_weather: use this to get the weather for a specific city
- get_current_city: use this to get the user's city

If a user asks you for the weather, make sure you know the location(city). 
If you can tell from the question that they mean wherever they are, 
use the get_current_city tool to find their location.
"""


# model = ChatDeepSeek(
#     model="deepseek-chat",
#     temperature=0.1,
#     max_tokens=1000,
#     timeout=30
#     # outher params
# )

@wrap_tool_call
def aop_log(request, handler):
    """log around request"""
    print("Before handle request")
    result = handler(request)
    print("After handler request")
    return result

@dynamic_prompt
def user_role_prompt(request: ModelRequest) -> str:
    """Generate system prompt based on user role."""
    user_role = request.runtime.context.user_role

    if user_role == "expert":
        print("Using expert prompt")
        return EXPERT_SYSTEM_PROMPT

    print("Using user prompt")
    return USER_SYSTEM_PROMPT

def create_qweather_forecaster():
    return create_agent(
        model="deepseek-chat",
        tools=[get_current_city, get_city_current_weather],
        context_schema=Context,
        response_format=ToolStrategy(ResponseFormat),
        checkpointer=checkpointer,
        middleware=[aop_log, user_role_prompt]
    )
