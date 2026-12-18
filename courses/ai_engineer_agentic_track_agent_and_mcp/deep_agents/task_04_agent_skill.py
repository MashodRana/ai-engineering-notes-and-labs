import os
from dotenv import load_dotenv

load_dotenv(override=True)
OPENROUTER_KEY = os.getenv("OPENROUTER_KEY")

from langchain.tools import tool
from langchain.messages import HumanMessage
from deepagents import create_deep_agent
from deepagents.backends import FilesystemBackend
from langchain_openrouter import ChatOpenRouter

from slide_kit import build_slide

sandbox_path = "./agent_sandbox"

@tool
def create_slide(title: str, key_points: list[str], recommendation: str) -> str:
    """
    create slide with provided resources and save the slide as fleet.pptx file.
    :param title:
    :param key_points:
    :param recommendation:
    :return:
    """
    outfile = os.path.join(sandbox_path, "fleet.pptx")

    build_slide(title, key_points, recommendation, outfile)
    from pptx import Presentation
    presentation = Presentation(outfile)
    print("Slide count:", len(presentation.slides))

    return f"Created PowerPoint at {outfile}"


slide_maker_subagent = {
    "name": "slide-maker",
    "description": "Will create slide with the provided skills.",
    "system_prompt":"You are expert in build powerpoint slide. build the power point slide and save it to the provided destination",
    "tools": [create_slide,],
    "skills": ["/skills/fleet-slide/"]
}

filesystem_backend = FilesystemBackend(
    root_dir=sandbox_path,
    virtual_mode=True
)
llm = ChatOpenRouter(
    model="qwen/qwen4-35b-a3b:floor",
    api_key=OPENROUTER_KEY
)

system_prompt = "You prepare research for presentation by delegating to your slide-maker sub-agent."
deep_agent = create_deep_agent(
    model=llm,
    system_prompt=system_prompt,
    subagents=[slide_maker_subagent],
    backend=filesystem_backend
)

messages = {
    "messages":[
        HumanMessage("read the fleet.md file and give me a slide.")
    ]
}
resp = deep_agent.invoke(messages)
print(resp["messages"][-1].content)
