import asyncio
import os

from agents.mcp import MCPServerStdio, MCPServerStdioParams

playwright_params: MCPServerStdioParams = {
    "command": "npx",
    "args": ["-y", "@playwright/mcp@latest"]
}

sandbox_path = os.path.abspath(
    os.path.join(os.getcwd(), "sandbox")
)

files_params: MCPServerStdioParams = {
    "command": "npx",
    "args": [
        "-y",
        "@modelcontextprotocol/server-filesystem",
        sandbox_path
    ]
}

async def main():
    async with MCPServerStdio(playwright_params) as play_client:
        play_tools = await play_client.list_tools()

        async with MCPServerStdio(files_params) as fs_client:
            fs_tools = await fs_client.list_tools()

    for tool in play_tools:
        print(tool.name)

    for tool in fs_tools:
        print(tool.name)

if __name__ == "__main__":
    asyncio.run(main())