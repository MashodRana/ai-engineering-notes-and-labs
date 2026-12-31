import os

from dotenv import load_dotenv
from openai import AsyncOpenAI
from agents import (
    Agent,
    Runner,
    OpenAIChatCompletionsModel,
    set_default_openai_api,
    set_tracing_disabled,

)

from templates import researcher_instructions
from mcpservers import researcher_mcp_servers

load_dotenv(override=True)
OPENROUTER_KEY = (
    os.getenv("OPENROUTER_API_KEY")
    or os.getenv("OPENROUTER_KEY")
)
set_default_openai_api("chat_completions")
set_tracing_disabled(False)

client = AsyncOpenAI(
    api_key=OPENROUTER_KEY,
    base_url="https://openrouter.ai/api/v1"
)

model = OpenAIChatCompletionsModel(
    openai_client=client,
    model="qwen/qwen4-35b-a3b:floor"
)


async def get_researcher(name):
    return Agent(
        name=name,
        model=model,
        instructions=researcher_instructions(),
        mcp_servers=researcher_mcp_servers(name)
    )
