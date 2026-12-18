import os
from dotenv import load_dotenv

load_dotenv(override=True)
OPENROUTER_KEY = os.getenv("OPENROUTER_KEY")

from deepagents import create_deep_agent
from langchain_openrouter import ChatOpenRouter
from langchain.messages import HumanMessage

llm = ChatOpenRouter(
    model="qwen/qwen4-35b-a3b:floor",
    api_key=OPENROUTER_KEY
)
sandbox_path = "/home/mashodrana/projects/personal/ai-engineering-notes-and-labs/agent_sandbox"
system_prompt="You are a helpful assistant who just not answer question, who understand the question create a plan if needed then complete task as per plan and finally write the report to the destination."


from deepagents.backends import FilesystemBackend
filesystem_backend = FilesystemBackend(
    root_dir=sandbox_path,
    virtual_mode=False
)

deep_agent = create_deep_agent(
    model=llm,
    system_prompt=system_prompt,
    backend=filesystem_backend
)

user_prompt = """
Create a short markdown briefing for a software team migrating a small Python application from a single script to a package.
Include three risks, three recommended steps, and a final recommendation.
Save the result to task_report.md
"""
messages = {
    "messages":[
        HumanMessage(user_prompt)
    ]
}
resp = deep_agent.invoke(messages)
print(resp["messages"][-1].content)