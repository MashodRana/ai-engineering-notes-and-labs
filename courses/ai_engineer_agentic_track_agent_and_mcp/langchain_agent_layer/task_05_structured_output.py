import os
from dotenv import load_dotenv

load_dotenv(override=True)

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

sys_prmt = "You are a travel assistant. Gather accurate city information using the available tools and return the requested structured report."
tools = [
    get_weather,
    get_population
]

class CityReport(BaseModel):
    city: str = Field(description="The name of the city")
    weather: str = Field(description="The temperature of the city in degree")
    population: int = Field(description="The population number of the city")

from langchain_openrouter import ChatOpenRouter
from langchain.agents import create_agent
from langchain.messages import HumanMessage

llm = ChatOpenRouter(
    model="qwen/qwen4-35b-a3b:floor",
    api_key=OPENROUTER_KEY
)

agent = create_agent(
    model=llm,
    system_prompt=sys_prmt,
    tools=tools,
    response_format=CityReport
)

messages = {
    "messages":[HumanMessage("Give me a report on London.")]
}
resp = agent.invoke(messages)
print(resp["messages"][-1].content)
print(resp["structured_response"].city)
print(resp["structured_response"].weather)
print(resp["structured_response"].population)














