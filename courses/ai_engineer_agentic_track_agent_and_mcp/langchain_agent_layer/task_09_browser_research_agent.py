import os
from dotenv import load_dotenv

load_dotenv(override=True)
OPENROUTER_KEY = os.getenv("OPENROUTER_KEY")

from langchain_openrouter import ChatOpenRouter
from langchain.agents import create_agent
from langchain_mcp_adapters.client import MultiServerMCPClient

mcp_client = MultiServerMCPClient({
    "playwright": {
        "transport": "stdio",
        "command": "npx",
        "args": ["-y", "@playwright/mcp@latest", "--isolated"],
    }
})

llm = ChatOpenRouter(
    model="qwen/qwen4-35b-a3b:floor",
    api_key=OPENROUTER_KEY
)
system_prompt = "You are a web research assistant. Use the browser tools to complete the task, then report clearly."

messages = {
    "messages": [
        {
            "role": "user",
            "content": "Go to https://news.ycombinator.com and tell me the titles of the top three stories on the front page."
        }
    ]
}


async def _run():
    tools = await mcp_client.get_tools()
    agent = create_agent(
        model=llm,
        tools=tools,
        system_prompt=system_prompt
    )
    resp = await agent.ainvoke(messages)
    print(resp["messages"][-1].content)

import asyncio
asyncio.run(_run())