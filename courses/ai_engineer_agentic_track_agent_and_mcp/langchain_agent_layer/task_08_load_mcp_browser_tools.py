from langchain_mcp_adapters.client import MultiServerMCPClient
import asyncio


client = MultiServerMCPClient({
    "playwright": {
        "transport": "stdio",
        "command": "npx",
        "args": ["-y", "@playwright/mcp@latest", "--isolated"],
    }

})

async def run_async():
    tools = await client.get_tools()

    print("Number of tools: ", len(tools))
    for tool in tools:
        print("Tool name: ", tool.name)

asyncio.run(run_async())
