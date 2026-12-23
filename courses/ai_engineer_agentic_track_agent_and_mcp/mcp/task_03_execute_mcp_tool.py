import asyncio
from agents.mcp import MCPServerStdio, MCPServerStdioParams


fetch_params: MCPServerStdioParams = {
    "command": "uvx",
    "args":["mcp-server-fetch"]
}


async def main():
    async with MCPServerStdio(fetch_params) as client:
        tools = await client.list_tools()
        tool = None
        for tl in tools:
            if tl.name == 'fetch':
                tool = tl
        if tool is None:
            return
        result = await client.call_tool(tool.name, {"url":"https://mashodrana.github.io/"})
        print(result)


if __name__ == "__main__":
    asyncio.run(main())