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


TOPICS = {
    "langgraph state": "State is the shared data structure that flows through nodes in a LangGraph workflow.",
    "node": "A Node is a function or runnable that reads State and returns a State update.",
    "conditional edge": "A Conditional Edge chooses the next Node based on the current State."
}


@tool
def lookup_topic(topic: str) -> str:
    """
    The method return the provided topic details if exist either return the fallback message
    :param topic:
    :return:
    """
    return TOPICS.get(topic.lower()) or f"the provided topic '{topic}' not found in our knowledge base."

llm = ChatOpenRouter(
    model="qwen/qwen4-35b-a3b:floor",
    api_key=OPENROUTER_KEY
)

worker = create_agent(
    model=llm,
    system_prompt="You are an helpful assistant, who explain the user asked topic by using the provided tools.",
    tools=[lookup_topic],
    checkpointer=InMemorySaver()
)

user_prompt = "Explain LangGraph State in simple terms using the course knowledge base."
messages = {
    "messages": [
        HumanMessage(user_prompt)
    ]
}

config: RunnableConfig = {
    "configurable": {"thread_id": "topic-finder"}
}


async def ask():
    resp = await worker.ainvoke(messages,config)
    print(resp["messages"][-1].content)


asyncio.run(ask())