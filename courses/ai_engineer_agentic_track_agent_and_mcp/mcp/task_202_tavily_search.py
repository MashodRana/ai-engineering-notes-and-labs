import asyncio
import os

from dotenv import load_dotenv
from agents.mcp import MCPServerStdioParams, MCPServerStdio

load_dotenv(override=True)

tavily_api_key=os.getenv("TAVILY_API_KEY")


async def main():
    server_params = MCPServerStdioParams(
        command="npx",
        args=["-y", "tavily-mcp@latest"],
        env={
            **os.environ,
            "TAVILY_API_KEY": tavily_api_key,
        },
    )

    async with MCPServerStdio(server_params) as tavily_server:
        tools = await tavily_server.list_tools()
        tool_names = [tool.name for tool in tools]
        print(f"Discovered {len(tool_names)} Tavily MCP tools:")
        for tool in tools:
            print(f"  - {tool.name}: {tool.description}")


if __name__ == "__main__":
    asyncio.run(main())
