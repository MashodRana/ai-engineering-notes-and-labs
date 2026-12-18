import os
from dotenv import load_dotenv

load_dotenv(override=True)
OPENROUTER_KEY = os.getenv("OPENROUTER_KEY")


from langchain.messages import HumanMessage
from langchain.agents import create_agent
from langchain_openrouter import ChatOpenRouter
from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.checkpoint.memory import MemorySaver
from langchain_core.runnables import RunnableConfig
from langchain.agents.middleware import wrap_tool_call


system_prompt = "You are a web research assistant. Use browser tools, but never navigate to blocked domains."
first_task_messages = {
    "messages": [
        HumanMessage("Go to https://news.ycombinator.com and tell me the page title.")
    ]
}

second_task_messages = {
    "messages": [
        HumanMessage("Go to https://example.com and tell me the page title.")
    ]
}

llm = ChatOpenRouter(
    model="qwen/qwen4-35b-a3b:floor",
    api_key=OPENROUTER_KEY
)
mcp_client = MultiServerMCPClient({
    "playwright": {
        "transport": "stdio",
        "command": "npx",
        "args": ["-y", "@playwright/mcp@latest", "--isolated"],
    }
})

config: RunnableConfig = {
    "configurable": {
        "thread_id": "search-agent"
    }
}

blocked_list = [
    "example.com",
    "facebook.com"
]

@wrap_tool_call
async def validate_block_site(req, handler):
    if req.tool_call.get("name")=="browser_navigate":
        url = req.tool_call.get("args",{}).get("url")
        for blocked_item in blocked_list:
            if blocked_item in url:
                print("Don't have permission to visit this site.")
                return "Don't have permission to visit this site."
    return await handler(req)


async def main():
    tools = await mcp_client.get_tools()
    agent = create_agent(
        model=llm,
        system_prompt=system_prompt,
        tools=tools,
        checkpointer=MemorySaver(),
        middleware=[validate_block_site,]
    )
    resp = await agent.ainvoke(
        first_task_messages,
        config
    )
    print(resp["messages"][-1].content)

    resp = await agent.ainvoke(
        second_task_messages,
        config
    )
    print(resp["messages"][-1].content)


import asyncio
asyncio.run(main())