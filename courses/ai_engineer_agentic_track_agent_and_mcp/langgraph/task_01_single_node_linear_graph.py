from typing import Annotated
from typing_extensions import TypedDict

from langgraph.graph.message import add_messages


class State(TypedDict):
    messages: Annotated[list, add_messages]


def reply_node(state: State):
    print(state)
    return {
        "messages":[{"role":"assistant", "content": "I can help you on engineering."}]
    }


from langgraph.graph import StateGraph, START, END


graph_builder = StateGraph(State)

graph_builder.add_node("reply", reply_node)

graph_builder.add_edge(START, "reply")
graph_builder.add_edge("reply", END)

compiled_graph = graph_builder.compile()

init_state = State(messages=[{"role":"user", "content": "Hello, whats up?"}])

print(init_state)
response = compiled_graph.invoke(init_state)
print(response["messages"][-1].content)