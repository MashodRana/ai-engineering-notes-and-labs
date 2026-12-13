import os
from dotenv import load_dotenv

load_dotenv(override=True)

GOOGLE_API_KEY=os.getenv("GOOGLE_API_KEY")
GOOGLE_BASE_URL=os.getenv("GOOGLE_BASE_URL")


from typing import Annotated
from typing_extensions import TypedDict
from langgraph.graph.message import add_messages



class State(TypedDict):
    messages: Annotated[list, add_messages]

from langchain_google_genai import ChatGoogleGenerativeAI

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash",
    api_key=GOOGLE_API_KEY,
)

def reply_node(state: State):
    resp = llm.invoke(state["messages"])
    return {"messages":[
        {"role": "assistant", "content": resp.content[0]["text"]}
    ]}

from langgraph.graph import StateGraph, START, END

graph_builder = StateGraph(State)
graph_builder.add_node("reply", reply_node)
graph_builder.add_edge(START, "reply")
graph_builder.add_edge("reply", END)

compiled_graph = graph_builder.compile()

init_state = State(messages=[{"role":"user", "content":"Tell me about Langgraph within 15 words"}])
resp = compiled_graph.invoke(init_state)
print(resp["messages"][-1].content)