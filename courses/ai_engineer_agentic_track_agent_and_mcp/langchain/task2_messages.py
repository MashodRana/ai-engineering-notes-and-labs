import os
from dotenv import load_dotenv

load_dotenv(override=True)

GOOGLE_API_KEY=os.getenv("GOOGLE_API_KEY")
GOOGLE_BASE_URL=os.getenv("GOOGLE_BASE_URL")

from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage

messages = [
    HumanMessage("What is the capital of France?"),
    SystemMessage(
        "You are a terse assistant, so assist nicely and answer concisely with exactly five words no more, no less."),

]

llm = ChatOpenAI(
    model="gemini-3.5-flash",
    api_key=GOOGLE_API_KEY,
    base_url=GOOGLE_BASE_URL
)

response = llm.invoke(messages)
print(response.content)
