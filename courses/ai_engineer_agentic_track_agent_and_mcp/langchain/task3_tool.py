import os
from dotenv import load_dotenv

load_dotenv(override=True)

GOOGLE_API_KEY=os.getenv("GOOGLE_API_KEY")
GOOGLE_BASE_URL=os.getenv("GOOGLE_BASE_URL")

from langchain_openai import ChatOpenAI
from langchain_core.tools import tool


@tool
def get_weather(city: str)->str:
    """ This function return fictional weather data"""

    cities = {
        "dhaka": "The temperature in Dhaka is 23",
        "london": "The temperature in London is 25",
        "tokyo": "The temperature in Tokyo is 30"
    }

    return cities.get(city.lower()) or f"{city}, is unknown."

print(get_weather.name)
print(get_weather.args)
print(get_weather.description)
print(get_weather.invoke({"city":"Dhaka"}))
print(get_weather.invoke({"city":"Canada"}))
print(get_weather.invoke({}))

