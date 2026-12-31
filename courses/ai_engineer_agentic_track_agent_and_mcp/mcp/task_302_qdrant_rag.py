import asyncio
import os
from dotenv import load_dotenv

load_dotenv(override=True)

OPENROUTER_KEY = (
    os.getenv("OPENROUTER_API_KEY")
    or os.getenv("OPENROUTER_KEY")
)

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

system_prompt = (
    "Use the attached Qdrant MCP tools according to their discovered schemas. "
    "Store requested items with qdrant-store, retrieve relevant context with qdrant-find, "
    "and answer only from the retrieved results without guessing tool arguments."
)

user_prompt = (
    "Store these three items in Qdrant using qdrant-store:\n"
    "1. MCP supports stdio and HTTP transports for tool/resource discovery.\n"
    "2. OpenAI Agents SDK attaches MCP servers via MCPServerStdio.\n"
    "3. Vector search retrieves semantically similar notes before answering.\n"
)

from agents.mcp import MCPServerStdioParams, MCPServerStdio
from agents import Agent, Runner

async def main():
    server_params = MCPServerStdioParams(
        command="uvx",
        args=["mcp-server-qdrant"],
        env={
            **os.environ,
            "QDRANT_LOCAL_PATH": QDRANT_LOCAL_PATH,
            "COLLECTION_NAME": COLLECTION_NAME,
        }
    )
    async with MCPServerStdio(
            server_params,
            client_session_timeout_seconds=60 ) as qdrant_mcp:
        agent = Agent(
            name="rag-agent",
            model=model,
            mcp_servers=[qdrant_mcp,],
            instructions=system_prompt,
        )
        res = await Runner.run(agent, user_prompt)
        print(res.final_output)
        user_prompt2 = "How can an AI agent execute external capabilities?"
        res = await Runner.run(agent, user_prompt2)
        print(res.final_output)


if __name__ == "__main__":
    asyncio.run(main())
