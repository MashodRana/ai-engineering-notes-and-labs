import os
from dotenv import load_dotenv

load_dotenv(override=True)

GOOGLE_API_KEY=os.getenv("GOOGLE_API_KEY")
GOOGLE_BASE_URL=os.getenv("GOOGLE_BASE_URL")

cities = {
    "dhaka": "23 degree centigrade",
    "london": "25 degree centigrade",
    "tokyo": "30 degree centigrade"
}

from langchain_core.tools import tool


@tool
def get_weather(city: str) -> str:
    """
    This function return fictional weather data.
    :param city:
    :return:
    """
    return cities.get(city.lower()) or "Unknown"

tool_maps = {
    "get_weather": get_weather
}

tools = [v for k, v in tool_maps.items()]


# creating LLM
from langchain_openai import ChatOpenAI


llm = ChatOpenAI(
    model="gemini-3.5-flash",
    api_key=GOOGLE_API_KEY,
    base_url=GOOGLE_BASE_URL
)

llm_with_tools = llm.bind_tools(tools)


from langchain_core.messages import HumanMessage, SystemMessage

messages = [
    SystemMessage("You are weather specialist, you will tell the weather of the city by utilizing tools thta will be provided to you"),
    HumanMessage("What is the weather in Dhaka?"),
]

response = llm_with_tools.invoke(messages)
print(response.content)
print(response.tool_calls)

tool = tool_maps.get(response.tool_calls[0]["name"])
tool_result = tool.invoke(response.tool_calls[0]["args"])

print(tool_result)
















