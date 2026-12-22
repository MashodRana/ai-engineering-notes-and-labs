from agents.mcp import MCPServerStdio, MCPServerStdioParams

fetch_params: MCPServerStdioParams = {
    "command": "uvx",
    "args": ["mcp-server-fetch"]
}

async def main():
    async with MCPServerStdio(
        params=fetch_params
    ) as client:
        tool_list = await client.list_tools()
    print(len(tool_list))
    print(tool_list)

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())