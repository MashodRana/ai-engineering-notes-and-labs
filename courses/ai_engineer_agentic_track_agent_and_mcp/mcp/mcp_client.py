import os
import sys
from pathlib import Path
import asyncio

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

MESSAGE = "Manual MCP Client successfully invoked Telegram Tool!"

async def main():
    server_path = Path(__file__).resolve().with_name("push_server.py")
    server_params = StdioServerParameters(
        command=sys.executable,
        args=[str(server_path),]
    )
    async with stdio_client(server_params) as (read_stream, write_stream):
        async with ClientSession(read_stream, write_stream) as session:
            init_result = await session.initialize()
            print("Server: ", init_result.server_info)

            tools = await session.list_tools()
            print(tools)

            res = await session.call_tool("send_push_notification", {"args": {"message": MESSAGE}})
            print(res)


if __name__ == "__main__":
    asyncio.run(main())
