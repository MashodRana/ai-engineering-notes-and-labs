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


from langchain.agents import create_agent
from langchain_openrouter import ChatOpenRouter

llm = ChatOpenRouter(
    model="qwen/qwen4-35b-a3b:floor",
    api_key=OPENROUTER_KEY
)

sys_prmt = "You are a travel assistant. Use your tools to answer questions about cities."
tools = [
    get_weather,
    get_population
]

agent = create_agent(
    model=llm,
    system_prompt=sys_prmt,
    tools=tools
)

graph = agent.get_graph()
png_data = graph.draw_mermaid_png()
with open("task_03_agent_graph.png", "wb") as image_file:
    image_file.write(png_data)

print("Graph saved as task_03_agent_graph.png")