import os
from dotenv import load_dotenv

load_dotenv(override=True)

OPENROUTER_KEY=os.getenv("OPENROUTER_KEY")

from langchain_openrouter import ChatOpenRouter
from langchain.tools import tool
from langchain.messages import HumanMessage, SystemMessage, ToolMessage, AIMessage

sys_msg = SystemMessage("""
Internal eng assistant.
If user ask deployment status/version/region/health → must use get_service_status tool.
Never guess status.
Unknown service → say not registered.
After tool result → answer short.
""")

llm = ChatOpenRouter(
    model="qwen/qwen4-35b-a3b:floor",
    api_key=OPENROUTER_KEY
)


SERVICE_STATUS = {
    "payments": "operational",
    "search": "degraded",
    "notifications": "operational",
}

@tool
def get_service_status(service_name: str) -> str:
    """
    this method return deterministic service status by service name
    :param service_name:
    :return:
    """
    return SERVICE_STATUS.get(service_name, "unknown")

tools = [get_service_status]
tools_by_name = {tool.name: tool for tool in tools}
llm_with_tools = llm.bind_tools(tools)


from typing import Annotated
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode, tools_condition
from langgraph.checkpoint.memory import MemorySaver
from langchain_core.runnables import RunnableConfig


class State(TypedDict):
    messages: Annotated[list, add_messages]
    spanish: str

def reply_node(state: State):

    resp = llm_with_tools.invoke(state["messages"])

    return {
        "messages": [resp]
    }

def translator_node(state: State):
    messages = [
        SystemMessage(
            "Translate the provided text into Spanish. "
            "Return only the translation. "
            "Do not add explanations, alternatives, greetings, or identity claims."
        ),
        HumanMessage(state["messages"][-1].content)
    ]
    resp = llm.invoke(messages)
    return {
        "spanish": resp.content
    }

graph_builder = StateGraph(State)
graph_builder.add_node("reply", reply_node)
graph_builder.add_node("custom_tools", ToolNode(tools))
graph_builder.add_node("translator", translator_node)


graph_builder.add_edge(START, "reply")
graph_builder.add_conditional_edges(
    "reply",
    tools_condition,
    {"tools": "custom_tools", END: "translator"},
)
graph_builder.add_edge("custom_tools", "reply")
graph_builder.add_edge("translator", END)


init_msgs = [
    sys_msg,
    HumanMessage("My name is Mashod Rana")
]

init_state = State(messages=init_msgs)
checkpointer = MemorySaver()
config: RunnableConfig = {"configurable": {"thread_id": "workflow-1"}}
compiled_graph = graph_builder.compile(checkpointer=checkpointer)

resp = compiled_graph.invoke(init_state, config)

print(resp["messages"][-1].content)
print(resp["spanish"])

resp = compiled_graph.invoke(State(messages=[HumanMessage("What's my name?")]), config)
print(resp["messages"][-1].content)
print(resp["spanish"])