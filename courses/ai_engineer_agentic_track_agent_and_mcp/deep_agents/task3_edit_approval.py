import asyncio
import os
from dotenv import load_dotenv

load_dotenv(override=True)
OPENROUTER_KEY = os.getenv("OPENROUTER_KEY")

from langchain.agents import create_agent
from langchain_core.tools import tool
from langgraph.checkpoint.memory import InMemorySaver
from langchain_openrouter import ChatOpenRouter
from langchain.messages import HumanMessage
from langchain_core.runnables import RunnableConfig
from langchain.agents.middleware import HumanInTheLoopMiddleware
from langgraph.types import Command


@tool
def book_meeting(person:str, day:str) -> str:
    """
    the method return the static answer about booked meeting.
    :param person:
    :param day:
    :return:
    """
    return f"Meeting booked with {person} on {day}."


llm = ChatOpenRouter(
    model="qwen/qwen4-35b-a3b:floor",
    api_key=OPENROUTER_KEY
)

worker = create_agent(
    model=llm,
    system_prompt="You are an helpful assistant, who assist user with their day to day task, with their permission by using the available tools.",
    tools=[book_meeting],
    checkpointer=InMemorySaver(),
    middleware=[
        HumanInTheLoopMiddleware(
            interrupt_on={
                "book_meeting": True
            }
        )
    ]
)

user_prompt = "Book a meeting with Sam on Friday."
messages = {
    "messages": [
        HumanMessage(user_prompt)
    ]
}

config: RunnableConfig = {
    "configurable": {"thread_id": "meeting-assistant"}
}


async def ask():
    resp = await worker.ainvoke(messages,config)
    print(resp["messages"][-1].content)
    # 2. Check whether execution was interrupted
    interrupts = resp.get("__interrupt__", [])
    if not interrupts:
        return
    for interrupt in interrupts:
        print("\n--- HUMAN APPROVAL REQUIRED ---")

        print("Interrupt details:")
        print(interrupt.value)

    resp = await worker.ainvoke(
        Command(
            resume={
                "decisions":[{
                    "type": "edit",
                    "edited_action": {
                        "name": "book_meeting",
                        "args":{
                            "person": "Mashod Rana",
                            "day": "Tuesday"
                        }
                    }
                }]
            }
        ),
        config
    )
    print(resp["messages"][-1].content)


asyncio.run(ask())