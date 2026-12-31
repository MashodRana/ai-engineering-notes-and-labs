from researcher import get_researcher
from templates import research_tool, trader_instructions
from mcpservers import trader_mcp_servers

MAX_TURNS = 10


async def get_researcher_tool(name):
    researcher = await get_researcher(name)
    return{
        "tool": researcher.as_tool(
            tool_name="Researcher",
            tool_description=research_tool(),
            max_turns=MAX_TURNS
        ),
        "agent": researcher
    }

import os
from dotenv import load_dotenv

from openai import AsyncOpenAI
from agents import (
    OpenAIChatCompletionsModel,
    set_default_openai_api,
    Agent,
)

load_dotenv(override=True)

OPENROUTER_KEY = (
    os.getenv("OPENROUTER_API_KEY")
    or os.getenv("OPENROUTER_KEY")
)
set_default_openai_api("chat_completions")

client = AsyncOpenAI(
    api_key=OPENROUTER_KEY,
    base_url="https://openrouter.ai/api/v1"
)
model = OpenAIChatCompletionsModel(
    openai_client=client,
    model="qwen/qwen4-35b-a3b:floor"
)
async def get_trader(name):
    researcher = await get_researcher_tool(name)
    researcher_tool = researcher["tool"]
    research_agent = researcher["agent"]

    agent = Agent(
        name=name,
        model=model,
        instructions=trader_instructions(name),
        mcp_servers=trader_mcp_servers(),
        tools=[researcher_tool]
    )
    return { "agent": agent, "helper_agents": [research_agent]}


from contextlib import AsyncExitStack
from typing import Any

from agents import Agent, Runner
from agents.mcp import MCPServerStdio
import asyncio

from contextlib import AsyncExitStack


class Trader:
    def __init__(self, name: str, agent, helper_agents: list | None = None) -> None:
        self.name = name
        self.agent = agent
        self.helper_agents = helper_agents or []

    @classmethod
    async def create(cls, name: str) -> "Trader":
        trader = await get_trader(name)
        return cls(
            name=name,
            agent=trader["agent"],
            helper_agents=trader["helper_agents"],
        )

    async def run(self, user_query: str):
        all_agents = [self.agent] + self.helper_agents
        seen_servers: set[int] = set()

        async with AsyncExitStack() as stack:
            for agnt in all_agents:
                for server in agnt.mcp_servers:
                    if id(server) not in seen_servers:
                        seen_servers.add(id(server))
                        await stack.enter_async_context(server)

            result = await Runner.run(self.agent, user_query)

        return result

