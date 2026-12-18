import os
from dotenv import load_dotenv

load_dotenv(override=True)
OPENROUTER_KEY = os.getenv("OPENROUTER_KEY")

from langchain_community.tools import GoogleSerperRun
from langchain_community.utilities import GoogleSerperAPIWrapper
from langchain.messages import HumanMessage, AIMessage, ToolMessage
from langchain_openrouter import ChatOpenRouter
from deepagents import create_deep_agent
from deepagents.backends import FilesystemBackend


system_prompt = """
Compare the Tesla Model Y and Ford Mustang Mach-E for a 100-car sales fleet.
Delegate research on each vehicle to the vehicle-researcher sub-agent, then write a markdown comparison with a final recommendation to `fleet.md`.
"""

llm = ChatOpenRouter(
    model="qwen/qwen4-35b-a3b:floor",
    api_key=OPENROUTER_KEY
)

filesystem_backend = FilesystemBackend(
    root_dir="./agent_sandbox",
    virtual_mode=True
)
search = GoogleSerperRun(api_wrapper=GoogleSerperAPIWrapper())

research_sub_agent_system_prompt = """
You research one electric vehicle using the search tool and return three concise facts
that a fleet buyer would care about, such as price, range and charging.
"""
research_subagent = {
    "name": "vehicle-researcher",
    "description":"Do the research about single EV fleet",
    "system_prompt": research_sub_agent_system_prompt,
    "tools": [search,]
}
deep_agent = create_deep_agent(
    model=llm,
    system_prompt=system_prompt,
    backend=filesystem_backend,
    tools=[search],
    subagents=[research_subagent,]
)

user_prompt = """
Compare the Tesla Model Y and the Ford Mustang Mach-E as candidates for our 100-car sales fleet.
Research each vehicle, then write a short markdown comparison with a recommendation to fleet.md.
"""
messages = {
    "messages":[
        HumanMessage(user_prompt)
    ]
}

resp = deep_agent.invoke(messages)
print(resp["messages"][-1].content)

for message in resp["messages"]:

    if isinstance(message, AIMessage):
        for called_tool in message.tool_calls:
            print("Tool name:", called_tool["name"])

    elif isinstance(message, ToolMessage):
        print("Executed tool:", message.name)
