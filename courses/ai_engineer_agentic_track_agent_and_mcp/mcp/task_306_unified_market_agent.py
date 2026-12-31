import sys
from pathlib import Path
from agents.mcp import MCPServerStdioParams, MCPServerStdio, create_static_tool_filter
import os
from dotenv import load_dotenv

from openai import AsyncOpenAI
from agents import (
    OpenAIChatCompletionsModel,
    set_default_openai_api,
    set_tracing_disabled,
    Agent,
    Runner
)

load_dotenv(override=True)

OPENROUTER_KEY = (
    os.getenv("OPENROUTER_API_KEY")
    or os.getenv("OPENROUTER_KEY")
)

set_default_openai_api("chat_completions")
set_tracing_disabled(True)

client = AsyncOpenAI(
    api_key=OPENROUTER_KEY,
    base_url="https://openrouter.ai/api/v1"
)

model = OpenAIChatCompletionsModel(
    openai_client=client,
    model="qwen/qwen4-35b-a3b:floor"
)

system_prompt = """
You are an helpful information extractor about stock market with available tools
you have.
"""

async def main():
    server_path = Path(__file__).resolve().with_name("market_mcp_server.py")
    server_params = MCPServerStdioParams(
        command=sys.executable,
        args=[str(server_path), ]
    )
    async with MCPServerStdio(server_params) as mcp_server:
        tools = await mcp_server.list_tools()
        print(tools)
        agent = Agent(
            name="Stock Market Researcher",
            model=model,
            instructions=system_prompt,
            mcp_servers=[mcp_server]
        )
        result = await Runner.run(
            agent,
            "What is the simulated DSE stock price of GP?"
        )
        print(result.final_output)

        result2 = await Runner.run(
            agent,
            "What is the latest available stock price of AAPL?"
        )

        print(result2.final_output)

        result3 = await Runner.run(
            agent,
            ("Get the stock price of GPLSLS specifically from Yahoo Finance."
                "Do not use the DSE simulator as a fallback.")
        )
        print(result3.final_output)


import asyncio

if __name__ == "__main__":
    asyncio.run(main())