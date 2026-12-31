import asyncio
import os
from dotenv import load_dotenv

from agents.mcp import MCPServerStdioParams, MCPServerStdio


load_dotenv(override=True)

QDRANT_LOCAL_PATH = os.path.abspath(
    os.path.join(os.getcwd(), "memory/qdrant")
)
COLLECTION_NAME="knowledge"

async def main():
    server_params = MCPServerStdioParams(
        command="uvx",
        args=["mcp-server-qdrant"],
        env={
            **os.environ,
            "QDRANT_LOCAL_PATH":QDRANT_LOCAL_PATH,
            "COLLECTION_NAME":COLLECTION_NAME,
        }
    )
    async with MCPServerStdio(
            server_params,
            client_session_timeout_seconds=120 ) as qdrant_mcp:
        tools = await qdrant_mcp.list_tools()
        print(f"Discovered {len(tools)} qdrant MCP tools:")
        for tool in tools:
            print(f"  - {tool.name}: {tool.description}")


if __name__ == "__main__":
    asyncio.run(main())
