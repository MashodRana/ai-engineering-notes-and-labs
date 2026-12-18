import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv(override=True)
OPENROUTER_KEY = os.getenv("OPENROUTER_KEY")


from deepagents import create_deep_agent
from langchain_openrouter import ChatOpenRouter
from langchain_community.tools import GoogleSerperRun
from langchain_community.utilities import GoogleSerperAPIWrapper
from langchain.messages import HumanMessage
from langchain.tools import tool
from deepagents.backends import FilesystemBackend

def display_tool_call_trace(messages: list):
    from langchain.messages import AIMessage, ToolMessage

    for message in messages:
        if isinstance(message, AIMessage):
            for tool_call in message.tool_calls or []:
                print("\nAgent requested tool:")
                print("Name:", tool_call["name"])

        elif isinstance(message, ToolMessage):
            print("\nTool executed:")
            print("Name:", message.name)

SANDBOX_PATH="./agent_sandbox"
filesystem_backend = FilesystemBackend(
    root_dir=SANDBOX_PATH,
    virtual_mode=True
)


search = GoogleSerperRun(api_wrapper=GoogleSerperAPIWrapper())

research_sub_agent_system_prompt = """
You research one electric vehicle using the search tool and return three concise facts
that a fleet buyer would care about, such as price, range and charging.
"""
research_sub_agent = {
    "name": "vehicle-researcher",
    "description": "Do the research about single EV fleet",
    "system_prompt": research_sub_agent_system_prompt,
    "tools": [search,]
}

system_prompt = """
You are an EV fleet research analyst.

For every assignment:
1. Plan the research before acting.
2. Use the web search tool for current public EV charging facts.
3. Use the get_fleet_policy tool to understand the company’s evaluation criteria.
4. Compare the research findings against the fleet policy.
5. Write a concise markdown briefing to the exact file requested by the user.
6. Include a clear recommendation and explain which policy criteria support it.
7. After writing the requested file, use the verify_file tool to confirm that the file exists and report its size.
Do not claim success if verification fails.
"""

@tool
def get_fleet_policy():
    """
    return the static policy of fleet.
    :return:
    """
    policy = """
    Fleet policy: prioritize vehicles with at least 300 miles of range, DC fast charging support, strong safety ratings, and predictable maintenance costs. Recommendations above $60,000 require explicit justification.
    """
    return policy


@tool
def verify_file(path: str) -> str:
    """
        Verify whether a file exists and contains content.
    :param path:
    :return:
    """
    file_path = os.path.join(SANDBOX_PATH,path)
    file_path = Path(file_path)

    if not file_path.exists():
        return f"Verification failed: File does not exist at '{path}'."

    if not file_path.is_file():
        return f"Verification failed: '{path}' is not a file."

    if file_path.stat().st_size == 0:
        return f"Verification failed: File exists but contains no content."

    return f"Verification successful: File exists and contains content. Size: {file_path.stat().st_size} bytes."

llm = ChatOpenRouter(
    model="qwen/qwen4-35b-a3b:floor",
    api_key=OPENROUTER_KEY
)
deep_agent = create_deep_agent(
    model=llm,
    system_prompt=system_prompt,
    tools=[
        search,
        get_fleet_policy,
        verify_file
    ],
    subagents=[research_sub_agent,],
    backend=filesystem_backend
)

user_prompt = """
Research the US public EV charging landscape for a 100-car sales fleet. 
Use web search for current charging-network facts and use the fleet policy tool to evaluate what infrastructure characteristics matter. 
Write a markdown briefing with a recommendation to charging.md.
"""

messages = {
    "messages":[
        HumanMessage(user_prompt)
    ]
}
resp = deep_agent.invoke(messages)
print(resp["messages"][-1].content)

display_tool_call_trace(resp["messages"])