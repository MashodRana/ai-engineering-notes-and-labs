import os
from dotenv import load_dotenv

load_dotenv(override=True)

GOOGLE_API_KEY=os.getenv("GOOGLE_API_KEY")
GOOGLE_BASE_URL=os.getenv("GOOGLE_BASE_URL")
OPENROUTER_KEY=os.getenv("OPENROUTER_KEY")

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


@tool
def get_share_price(symbol: str) -> float | str:
    """
    The method returns fictional share price against their ticker/symbol for fiew companies.
    :param symbol:
    :return:
    """
    prices = {
        "AAPL": 341.43,
        "NVDA": 125.57,
        "MSFT": 441.60,
        "GOOGL": 271.98,
        "AMZN": 249.89
    }
    return prices.get(symbol.upper()) or "Unknown"


tool_maps = {
    "get_weather": get_weather,
    # "get_share_price": get_share_price
}

tools = [v for k, v in tool_maps.items()]



from langchain_core.messages import HumanMessage, ToolMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_openrouter import ChatOpenRouter

llm = ChatOpenRouter(
    model="google/gemini-3.5-flash",
    api_key=OPENROUTER_KEY,
)

llm_with_tools = llm.bind_tools(tools)
messages = [
    HumanMessage("What is the share price of Amazon?")
]

response = llm_with_tools.invoke(messages)

print(response.content)
if not response.tool_calls:
    exit(0)
messages.append(response)

for req_tool in response.tool_calls:
    _tool = tool_maps.get(req_tool["name"])
    if not _tool:
        messages.append(ToolMessage(
            content="Unknown Tool",
            tool_call_id=req_tool["id"]
        ))
    res = _tool.invoke(req_tool["args"])
    messages.append(ToolMessage(
        content=res,
        tool_call_id=req_tool["id"]
    ))

response = llm_with_tools.invoke(messages)

print(response.content)