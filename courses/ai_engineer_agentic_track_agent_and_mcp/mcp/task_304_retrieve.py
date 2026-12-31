import asyncio
import os
from dotenv import load_dotenv

load_dotenv(override=True)

OPENROUTER_KEY = (
    os.getenv("OPENROUTER_API_KEY")
    or os.getenv("OPENROUTER_KEY")
)
tavily_api_key = os.getenv("TAVILY_API_KEY")

QDRANT_LOCAL_PATH = os.path.abspath(
    os.path.join(os.getcwd(), "memory/qdrant")
)
COLLECTION_NAME="knowledge"

from openai import AsyncOpenAI
from agents import OpenAIChatCompletionsModel, set_default_openai_api, set_tracing_disabled

set_default_openai_api("chat_completions")
set_tracing_disabled(True)

client = AsyncOpenAI(
    api_key=OPENROUTER_KEY,
    base_url="https://openrouter.ai/api/v1"
)

model = OpenAIChatCompletionsModel(
    openai_client=client,
    model="qwen/qwen4-35b-a3b:floor"
)

system_prompt =  """
Always call `qdrant-find` before answering any user question.
Extract relevant context from the retrieved documents.
Answer strictly using the retrieved context—do not rely on outside knowledge or assumptions.
If the retrieved context does not contain the answer, explicitly state that the answer is not in the retrieved context.
"""

user_prompt = (
    "What are the key differences between MCP tools and MCP resources?"
)

from agents.mcp import MCPServerStdioParams, MCPServerStdio, create_static_tool_filter
from agents import Agent, Runner


qdrant_params = MCPServerStdioParams(
    command="uvx",
    args=["mcp-server-qdrant"],
    env={
        **os.environ,
        "QDRANT_LOCAL_PATH": QDRANT_LOCAL_PATH,
        "COLLECTION_NAME": COLLECTION_NAME,
    }
)

def log_tool_call(res):
    for item in res.new_items:
        item_type = getattr(item, "type", "")
        raw = getattr(item, "raw_item", None)

        if item_type == "tool_call_item":
            name = getattr(item, "name", None) or (
                raw.get("name") if isinstance(raw, dict) else getattr(raw, "name", None)
            )
            print("Tool:", name)

        elif item_type == "tool_call_output_item":
            output = getattr(item, "output", None)
            if output is None and isinstance(raw, dict):
                output = raw.get("output")
            print("Result:", output)


async def main():
    qdrant_filter = create_static_tool_filter(
        allowed_tool_names=["qdrant-find"]
    )
    async with MCPServerStdio(
            params=qdrant_params,
            tool_filter=qdrant_filter,
            client_session_timeout_seconds=30,
        ) as qdrant_server:

        agent = Agent(
            name="rag-retrive-agent",
            model=model,
            mcp_servers=[qdrant_server],
            instructions=system_prompt,
        )
        res = await Runner.run(agent, user_prompt)
        log_tool_call(res)
        print(res.final_output)
        print("=================================================")
        res = await Runner.run(
            agent,
            "What is the exact collection creation date recorded in my stored research?"
        )
        log_tool_call(res)
        print(res.final_output)




if __name__ == "__main__":
    asyncio.run(main())
