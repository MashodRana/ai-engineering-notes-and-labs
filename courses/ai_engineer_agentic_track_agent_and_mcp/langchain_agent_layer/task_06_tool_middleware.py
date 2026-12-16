import os
from dotenv import load_dotenv

load_dotenv(override=True)
OPENROUTER_KEY = os.getenv("OPENROUTER_KEY")

from langchain.tools import tool

WEATHER_DATA = {
    "london": "rainy, 14 degrees",
    "rome": "sunny, 27 degrees",
}

POPULATION_DATA = {
    "london": "8.9 million",
    "rome": "2.8 million",
}

@tool
def get_weather(city: str) -> str:
    """Get the current weather for a given city."""
    return WEATHER_DATA.get(city.strip().lower(), "clear, 20 degrees")

@tool
def get_population(city: str) -> str:
    """Get the population of a given city."""
    return POPULATION_DATA.get(city.strip().lower(), "unknown")

from pydantic import BaseModel, Field
from langchain_openrouter import ChatOpenRouter
from langchain.agents import create_agent
from langchain.messages import HumanMessage
from langchain.agents.middleware import wrap_tool_call


class CityReport(BaseModel):
    city: str = Field(description="The name of the city")
    people: str = Field(description="The number of people of the city")
    weather: str = Field(description="The temperature of the city in degrees")

@wrap_tool_call
def logging_tool_call(request, handler):
    print(f"Name of the tool: {request.tool_call["name"]}, args:", request.tool_call["args"])
    return handler(request)


llm = ChatOpenRouter(
    model="qwen/qwen4-35b-a3b:floor",
    api_key=OPENROUTER_KEY
)

system_prompt = "You are a travel assistant. Use your tools and report the results clearly."
tools = [
    get_weather,
    get_population
]
agent = create_agent(
    model=llm,
    system_prompt=system_prompt,
    tools=tools,
    response_format=CityReport,
    middleware=[logging_tool_call,]
)


messages = {
    "messages": [HumanMessage("What are the weather and population of both London and Rome?")]
}

resp = agent.invoke(messages)
print(resp["structured_response"].city)
print(resp["structured_response"].weather)
print(resp["structured_response"].people)