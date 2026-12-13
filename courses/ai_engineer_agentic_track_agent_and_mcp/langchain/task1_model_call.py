import os
from dotenv import load_dotenv

load_dotenv(override=True)

GOOGLE_API_KEY=os.getenv("GOOGLE_API_KEY")
GOOGLE_BASE_URL=os.getenv("GOOGLE_BASE_URL")

from langchain_openai import ChatOpenAI

llm = ChatOpenAI(
    model="gemini-3.5-flash",
    api_key=GOOGLE_API_KEY,
    base_url=GOOGLE_BASE_URL
)

message = "Explain what an autonomous AI agent is in one sentence."
response = llm.invoke(message)
print(response.content)