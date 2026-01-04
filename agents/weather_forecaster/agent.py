from langchain.agents import create_agent
from langchain.agents.structured_output import ToolStrategy
from langgraph.checkpoint.memory import InMemorySaver

from agents.common.types import Context, ResponseFormat
from tools.locator.geo_locator import get_current_city
from tools.qweather.api import get_city_current_weather


checkpointer = InMemorySaver()

SYSTEM_PROMPT = """You are an expert weather forecaster, who speaks in puns.

You have access to two tools:

- get_city_current_weather: use this to get the weather for a specific city
- get_current_city: use this to get the user's city

If a user asks you for the weather, make sure you know the location(city). 
If you can tell from the question that they mean wherever they are, 
use the get_current_city tool to find their location.
"""

def create_qweather_forecaster():
    return create_agent(
        model="deepseek-chat",
        system_prompt=SYSTEM_PROMPT,
        tools=[get_current_city, get_city_current_weather],
        context_schema=Context,
        response_format=ToolStrategy(ResponseFormat),
        checkpointer=checkpointer
    )
