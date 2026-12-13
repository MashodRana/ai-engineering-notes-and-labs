import os
from dotenv import load_dotenv

load_dotenv(override=True)

GOOGLE_API_KEY=os.getenv("GOOGLE_API_KEY")
GOOGLE_BASE_URL=os.getenv("GOOGLE_BASE_URL")


from pydantic import BaseModel, Field
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage


class Company(BaseModel):
    name: str = Field(description="Name of the company.")
    ticker: str = Field(description="Company ticker that is used for public share market.")
    founded_year: str = Field(description="The year when company was founded or established.")


messages = [
    SystemMessage("A structured information giver about companies from the public information."),
    HumanMessage("Tell me about Amazon the technology company.")
]

llm = ChatOpenAI(
    model="gemini-3.5-flash",
    api_key=GOOGLE_API_KEY,
    base_url=GOOGLE_BASE_URL
)

structured_output_llm = llm.with_structured_output(Company)

response = structured_output_llm.invoke(messages)

print(response.name)
print(response.ticker)
print(response.founded_year)
print(type(response.founded_year))








