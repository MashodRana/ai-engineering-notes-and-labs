from agents.mcp import MCPServerStdio, MCPServerStdioParams

fetch_params: MCPServerStdioParams = {
    "command": "uvx",
    "args": ["mcp-server-fetch"]
}

async def main():
    async with MCPServerStdio(fetch_params) as client:
        tool_list = await client.list_tools()

    for tool in tool_list:
        print(tool.name)
        print(tool.description)
        print(tool.inputSchema)
        print()

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())