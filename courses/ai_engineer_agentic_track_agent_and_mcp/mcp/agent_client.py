import logging
import os
import sys

from dotenv import load_dotenv


logging.basicConfig(level=logging.INFO, stream=sys.stderr)
logger = logging.getLogger("push_server")

load_dotenv(override=True)

OPENROUTER_KEY = (
    os.getenv("OPENROUTER_API_KEY")
    or os.getenv("OPENROUTER_KEY")
)


from openai import AsyncOpenAI
from agents import (
    Agent,
    Runner,
    set_default_openai_api,
    set_tracing_disabled,
    OpenAIChatCompletionsModel
)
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

system_prompt = """
an helpful assistant for user day to day task.
"""
user_prompt="""
Send two separate Telegram notifications. First say "Deployment started". Second say "Deployment completed".
"""

async def _run():
    from pathlib import Path
    from agents.mcp import MCPServerStdio, MCPServerStdioParams

    server_script = Path(__file__).resolve().with_name("push_server.py")

    # Use ["-m", "push_server"] instead if push_server is a package/module.
    server_params: MCPServerStdioParams = {
        "command": sys.executable,
        "args": [str(server_script)],
    }
    async with MCPServerStdio(server_params) as mcp_client:
        agent = Agent(
            name="notifier",
            model=model,
            instructions=system_prompt,
            mcp_servers=[mcp_client,]
        )

        resp = await Runner.run(
            agent,
            user_prompt
        )
        print(resp.final_output)


def main():
    import asyncio
    asyncio.run(_run())


if __name__ == "__main__":
    main()