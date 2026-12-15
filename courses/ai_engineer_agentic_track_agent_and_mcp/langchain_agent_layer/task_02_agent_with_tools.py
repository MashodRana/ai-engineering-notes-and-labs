import os
from dotenv import load_dotenv

load_dotenv(override=True)
OPENROUTER_KEY = os.getenv("OPENROUTER_KEY")


from langchain.agents import create_agent
from langchain_openrouter import ChatOpenRouter
from langchain.tools import tool


llm = ChatOpenRouter(
    model="qwen/qwen4-35b-a3b:floor",
    api_key=OPENROUTER_KEY
)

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

sys_prmt = "You are a travel assistant. Use your tools to answer questions about cities."
tools = [
    get_weather,
    # get_population
]

agent = create_agent(
    model=llm,
    system_prompt=sys_prmt,
    tools=tools
)

messages = {
    "messages":[
        {"role":"user", "content": "What is the weather and population of Rome?"}
    ]
}

resp = agent.invoke(messages)
print(resp["messages"][-1].content)