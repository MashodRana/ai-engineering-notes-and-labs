import asyncio
import os

from dotenv import load_dotenv
from pydantic import BaseModel, Field

from langchain.agents import create_agent
from langchain_core.tools import tool
from langchain_openrouter import ChatOpenRouter
from langchain.agents.middleware import AgentMiddleware
from langchain.messages import ToolMessage


load_dotenv(override=True)

OPENROUTER_KEY = os.getenv("OPENROUTER_KEY")


INVENTORY = {
    "keyboard": 12,
    "mouse": 0,
    "monitor": 4,
}


@tool
def check_inventory(item: str) -> int:
    """
    the method return the static inventory for an item.
    :param item:
    :return:
    """
    item_name = item.strip().lower()
    item_num = INVENTORY.get(item_name)
    if item_num is None:
        raise Exception("Not found")
    return item_num


class TolerateMiddleware(AgentMiddleware):
    async def awrap_tool_call(self, request, handler):
        try:
            return await handler(request)
        except Exception as exc:
            return ToolMessage(
                content=f"Failed to execute the tool due to {exc}",
                tool_call_id=request.tool_call["id"]
            )


messages = {
    "messages": [
        {
            "role": "user",
            "content": "Check the inventory for a laptop and tell me how many are available.",
        }
    ]
}

llm = ChatOpenRouter(
    model="qwen/qwen4-35b-a3b:floor",
    api_key=OPENROUTER_KEY,
)


worker = create_agent(
    model=llm,
    system_prompt=(
        """Assistant that provide information about the inventory with available tools."""
    ),
    tools=[check_inventory],
    middleware=[
        TolerateMiddleware()
    ],
)


async def ask() -> None:
    resp = await worker.ainvoke(messages)
    print(resp["messages"][-1].content)

if __name__ == "__main__":
    asyncio.run(ask())