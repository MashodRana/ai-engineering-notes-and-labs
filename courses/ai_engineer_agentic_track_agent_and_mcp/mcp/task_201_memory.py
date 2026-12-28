import os
from dotenv import load_dotenv

load_dotenv(override=True)

OPENROUTER_KEY = (
    os.getenv("OPENROUTER_API_KEY")
    or os.getenv("OPENROUTER_KEY")
)


from openai import AsyncOpenAI
from agents import OpenAIChatCompletionsModel, set_default_openai_api, set_tracing_disabled

set_default_openai_api("chat_completions")
set_tracing_disabled(True)

memory_path = os.path.abspath(
    os.path.join(os.getcwd(), "memory/memory.json")
)

client = AsyncOpenAI(
    api_key=OPENROUTER_KEY,
    base_url="https://openrouter.ai/api/v1"
)
model = OpenAIChatCompletionsModel(
    openai_client=client,
    model="qwen/qwen4-35b-a3b:floor"
)

sys_prompt = """
You are a helpful assistant. Store user facts in the MCP memory  server using its knowledge graph tools before answering.
"""

user_prompt = """
Remember these details about me: My name is Mashod Rana,
I am a backend software engineer working with Python, FastAPI, and Flask,
and I am practicing MCP and AI agent engineering.
"""


async def main():
    from agents.mcp import MCPServerStdioParams, MCPServerStdio
    server_params = MCPServerStdioParams(
        command="npx",
        args=[
            "-y",
            "@modelcontextprotocol/server-memory"
        ],
        env={
            **os.environ,
            "MEMORY_FILE_PATH": memory_path
        }
    )
    async with MCPServerStdio(server_params) as memory_server_write:
        tools = await memory_server_write.list_tools()
        print("Session 1 tools:", [t.name for t in tools])

        from agents import Agent, trace, Runner
        agent_write = Agent(
            name="memory-writer",
            model=model,
            instructions=sys_prompt,
            mcp_servers=[memory_server_write]
        )

        with trace("memory-store-session"):
            store_result = await Runner.run(agent_write, user_prompt)

        print("\n--- Session 1 Response ---")
        print(store_result.final_output)

    async with MCPServerStdio(server_params) as memory_server_read:
        tools = await memory_server_read.list_tools()
        print("\nSession 2 tools:", [t.name for t in tools])

        agent_read = Agent(
            name="memory-reader",
            model=model,
            instructions=(
                "You are a helpful assistant. Query the MCP memory server first "
                "to answer questions about the user accurately."
            ),
            mcp_servers=[memory_server_read]
        )
        query_prompt = "What do you remember about me, my role, and my current focus?"
        with trace("memory-recall-session"):
            res = await Runner.run(
                agent_read,
                query_prompt
            )
            print("\n--- Session 2 Response ---")
            print(res.final_output)

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())