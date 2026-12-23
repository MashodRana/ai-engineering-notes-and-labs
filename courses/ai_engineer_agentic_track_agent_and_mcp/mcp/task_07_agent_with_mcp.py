import asyncio
import os

from dotenv import load_dotenv
from openai import AsyncOpenAI

from agents import Agent, Runner, OpenAIChatCompletionsModel, set_default_openai_api, set_tracing_disabled
from agents.mcp import MCPServerStdio, MCPServerStdioParams

load_dotenv(override=True)

OPENROUTER_KEY = os.getenv("OPENROUTER_API_KEY") or os.getenv("OPENROUTER_KEY")

# OpenRouter is compatible with OpenAI, but requires Chat Completions API
set_default_openai_api("chat_completions")
set_tracing_disabled(True)  # Avoid tracing errors caused by OpenRouter

client = AsyncOpenAI(
    api_key=OPENROUTER_KEY,
    base_url="https://openrouter.ai/api/v1",
)

model = OpenAIChatCompletionsModel(
    openai_client=client,
    model="qwen/qwen4-35b-a3b:floor",  # Please confirm this is a valid model ID on OpenRouter
)

fetch_params: MCPServerStdioParams = {
    "command": "uvx",
    "args": ["mcp-server-fetch"],
}


async def main():
    # Key: increase timeout to prevent first-run uvx/npm download from exceeding the default 5 seconds
    async with MCPServerStdio(
        params=fetch_params,
        client_session_timeout_seconds=60,
    ) as fetch_server:
        agent = Agent(
            name="Research Agent",
            instructions="A research agent, do the research and give it in a short format.",
            model=model,
            mcp_servers=[fetch_server],
        )

        result = await Runner.run(
            agent,
            "Visit https://mashodrana.github.io/ and summarize the webpage.",
        )
        print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())