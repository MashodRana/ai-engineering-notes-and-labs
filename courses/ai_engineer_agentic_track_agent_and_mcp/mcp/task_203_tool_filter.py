import asyncio
import os

from dotenv import load_dotenv
from openai import AsyncOpenAI
from agents.mcp import MCPServerStdioParams, MCPServerStdio, create_static_tool_filter
from agents import (
    Agent,
    Runner,
    OpenAIChatCompletionsModel,
    set_default_openai_api,
    set_tracing_disabled
)

load_dotenv(override=True)
set_default_openai_api("chat_completions")
set_tracing_disabled(True)

tavily_api_key=os.getenv("TAVILY_API_KEY")
OPENROUTER_KEY = (
    os.getenv("OPENROUTER_API_KEY")
    or os.getenv("OPENROUTER_KEY")
)


client = AsyncOpenAI(
    api_key=OPENROUTER_KEY,
    base_url="https://openrouter.ai/api/v1"
)

model = OpenAIChatCompletionsModel(
    openai_client=client,
    model="qwen/qwen4-35b-a3b:floor"
)

system_prompt = """
Find the latest developments in Model Context Protocol.

"""
user_prompt="""
Find the latest developments in Model Context Protocol.
Focus on recent technical improvements and official announcements.
"""

async def main():
    server_params = MCPServerStdioParams(
        command="npx",
        args=["-y", "tavily-mcp@latest"],
        env={
            **os.environ,
            "TAVILY_API_KEY": tavily_api_key,
        },
    )
    tool_filter = create_static_tool_filter(allowed_tool_names=[
        "tavily_search"
    ])
    async with MCPServerStdio(server_params, tool_filter=tool_filter, client_session_timeout_seconds=60) as tavily_server:
        tools = await tavily_server.list_tools()
        tool_names = [tool.name for tool in tools]
        print(f"Discovered {len(tool_names)} Tavily MCP tools:")
        for tool in tools:
            print(f"  - {tool.name}: {tool.description}")
        agent = Agent(
            name="Search Agent",
            model=model,
            instructions=system_prompt,
            mcp_servers=[tavily_server, ]
        )

        resp = await Runner.run(
            agent,
            user_prompt
        )
        print(resp.final_output)

if __name__ == "__main__":
    asyncio.run(main())
