import os
from dotenv import load_dotenv

load_dotenv(override=True)
OPENROUTER_KEY = os.getenv("OPENROUTER_KEY")

from langchain_openrouter import ChatOpenRouter
from langchain.agents import create_agent
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.messages import HumanMessage
from langchain_core.runnables import RunnableConfig
from langgraph.checkpoint.memory import MemorySaver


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

system_prompt = "You are a web research assistant. Use the browser tools to complete the task, then report clearly."
messages = {
    "messages":[
        HumanMessage("Go to https://news.ycombinator.com and report the titles of the top three stories on the front page.")
    ]
}
config: RunnableConfig = {"configurable":{
    "thread_id": "research-agent"
}}
async def main():
    tools = await mcp_client.get_tools()
    agent = create_agent(
        model=llm,
        tools=tools,
        system_prompt=system_prompt,
        checkpointer=MemorySaver()
    )
    resp = await agent.ainvoke(messages, config)
    print("first response")
    print(resp["messages"][-1].content)
    second_messages = {
        "messages":[
            HumanMessage("Which story did you list first, and what was its exact title?")
        ]
    }

    config["configurable"]["thread_id"] = "research-agent-2"
    resp = await agent.ainvoke(second_messages, config)
    print(resp["messages"][-1].content)

import asyncio
asyncio.run(main())