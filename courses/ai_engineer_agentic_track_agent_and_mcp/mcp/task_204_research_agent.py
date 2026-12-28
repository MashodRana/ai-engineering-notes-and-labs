import asyncio
import os
from dotenv import load_dotenv

load_dotenv(override=True)

OPENROUTER_KEY = (
    os.getenv("OPENROUTER_API_KEY")
    or os.getenv("OPENROUTER_KEY")
)
tavily_api_key = os.getenv("TAVILY_API_KEY")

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
    "Research the topic with tavily_search and write a concise summary "
    "covering architecture, tool discovery, and security model. Include source URLs."
)
user_prompt="""
Research the evolution of MCP.
Focus on its architecture, tool discovery,
and security model.
"""

from agents.mcp import MCPServerStdioParams, MCPServerStdio, create_static_tool_filter
from agents import Agent, Runner

async def main():
    server_params = MCPServerStdioParams(
        command="npx",
        args=["-y", "tavily-mcp@latest"],
        env={
            **os.environ,
            "TAVILY_API_KEY":tavily_api_key
        }
    )
    tool_filter = create_static_tool_filter(allowed_tool_names=["tavily_search"])
    async with MCPServerStdio(
            server_params,
            tool_filter=tool_filter,
            client_session_timeout_seconds=60 ) as tavily_mcp:
        agent = Agent(
            name="research-agent",
            model=model,
            mcp_servers=[tavily_mcp,],
            instructions=system_prompt,
        )
        res = await Runner.run(agent, user_prompt, max_turns=1)
        print(res.final_output)


if __name__ == "__main__":
    asyncio.run(main())
