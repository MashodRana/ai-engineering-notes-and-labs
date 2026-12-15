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

@tool
def get_weather(city: str) -> str:
    """Get the current weather for a given city."""
    return WEATHER_DATA.get(city.strip().lower(), "clear, 20 degrees")


tools = [get_weather]

from langchain_openrouter import ChatOpenRouter
from langchain.agents import create_agent
from langgraph.checkpoint.memory import MemorySaver
from langchain.messages import HumanMessage, AIMessage
from langgraph.config import RunnableConfig


llm = ChatOpenRouter(
    model="qwen/qwen4-35b-a3b:floor",
    api_key=OPENROUTER_KEY
)
agent = create_agent(
    model=llm,
    system_prompt="You are a travel assistant. Remember the user's trip destination and use tools when needed.",
    tools=tools,
    checkpointer=MemorySaver()
)

config: RunnableConfig = {
    "configurable":{
        "thread_id": "trip-assistant"
    }
}


resp = agent.invoke(
    {"messages":[HumanMessage("I am planning a trip to London."),]},
    config=config
)

print(resp["messages"][-1].content)

resp = agent.invoke(
    {"messages": [HumanMessage("What is the weather like where I am going on my trip?"),]},
    config=config
)
print("-------------")
print(resp["messages"][-1].content)















