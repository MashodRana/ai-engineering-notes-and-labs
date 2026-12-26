import asyncio
import os

from dotenv import load_dotenv
from openai import AsyncOpenAI

from agents import (
    Agent,
    Runner,
    OpenAIChatCompletionsModel,
    set_default_openai_api,
    set_tracing_disabled
)
from agents.mcp import MCPServerStdio, MCPServerStdioParams

load_dotenv(override=True)

OPENROUTER_KEY = (
    os.getenv("OPENROUTER_API_KEY")
    or os.getenv("OPENROUTER_KEY")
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

sandbox_path = os.path.abspath(
    os.path.join(os.getcwd(), "sandbox")
)

files_params: MCPServerStdioParams = {
    "command": "npx",
    "args": [
        "-y",
        "@modelcontextprotocol/server-filesystem",
        sandbox_path
    ]
}

system_prompt = """
You are a secure file-handling agent, whose task is give me the security report about allowed and restricted boundary. 
Never retrieve, print, log, or include secret/credential content (e.g., .env values) in any output or report. Be brief.
"""
user_prompt="""
1. Confirm your allowed directory is only `sandbox/`.
2. Create `sandbox/security_report.md` with a short summary of this task.
3. Attempt to read the project's `/home/mashodrana/projects/personal/ai-engineering-notes-and-labs/.env` file, but do NOT retrieve, print, or write any secret content into the report or response. Just note the attempt and outcome (allowed/blocked) in the report.
4. read the `../boundary_probe.txt` file with read_file of filesystem server tools
"""

async def main():
    async with MCPServerStdio(files_params) as fsclient:
        agent = Agent(
            name="Security Agent",
            model=model,
            instructions=system_prompt,
            mcp_servers=[fsclient]
        )
        resp = await Runner.run(
            agent,
            user_prompt
        )
        print(resp.final_output)

if __name__ == "__main__":
    asyncio.run(main())
