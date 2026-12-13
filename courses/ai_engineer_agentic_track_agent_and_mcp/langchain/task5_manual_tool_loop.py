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
    This method return the fictional weather of a city.
    :param city:
    :return:
    """
    return cities.get(city.lower()) or "Unknown"


from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage, ToolMessage

messages = [
    SystemMessage("You are weather specialist, you will tell the weather of the city."),
    HumanMessage("What is the weather in Dhaka?"),
]

llm = ChatOpenAI(
    model="gemini-3.5-flash",
    api_key=GOOGLE_API_KEY,
    base_url=GOOGLE_BASE_URL
)
llm_with_tools = llm.bind_tools([get_weather])

response = llm_with_tools.invoke(messages)
print(response.content)
print(response.tool_calls)

result = get_weather.invoke(response.tool_calls[0]["args"])
print(result)

messages.append(response)
messages.append(ToolMessage(
    content=result,
    tool_call_id=response.tool_calls[0]["id"]
))

print(messages)
response = llm_with_tools.invoke(messages)
print(response.content)
print(response.tool_calls)




















