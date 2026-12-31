import sys
import os
from pathlib import Path
from dotenv import load_dotenv

from agents.mcp import MCPServerStdio, MCPServerStdioParams, create_static_tool_filter

load_dotenv(override=True)

tavily_api_key = os.getenv("TAVILY_API_KEY")
massive_api_key = os.getenv("MASSIVE_API_KEY")
TIMEOUT = 120


def trader_mcp_servers():
    return [
        _get_market_mcp_server(),
        _get_account_server(),
        _get_push_server(),
    ]

def _get_market_mcp_server():
    params = MCPServerStdioParams(
        command="uvx",
        args=[
            "--with", "mcp<2",
            "--from", "git+https://github.com/massive-com/mcp_massive@v0.10.0",
            "mcp_massive"
        ],
        env={
            "MASSIVE_API_KEY": massive_api_key
        }
    )
    return MCPServerStdio(params, client_session_timeout_seconds=TIMEOUT)


def _get_account_server():
    server_path = Path(__file__).resolve().with_name("accounts_server.py")
    params = MCPServerStdioParams(
        command=sys.executable,
        args=[str(server_path)]
    )
    return MCPServerStdio(params, client_session_timeout_seconds=TIMEOUT)


def _get_push_server():
    server_path = Path(__file__).resolve().with_name("push_server.py")
    params = MCPServerStdioParams(
        command=sys.executable,
        args=[str(server_path)]
    )
    return MCPServerStdio(params, client_session_timeout_seconds=TIMEOUT)


def researcher_mcp_servers(name: str) -> list:
    fetch = MCPServerStdio(
        {"command": "uvx", "args": ["--with", "mcp<2", "mcp-server-fetch"]},
        client_session_timeout_seconds=TIMEOUT,
    )
    search = MCPServerStdio(
        {"command": "npx", "args": ["-y", "tavily-mcp@latest"], "env": {"TAVILY_API_KEY": tavily_api_key}},
        client_session_timeout_seconds=TIMEOUT,
        tool_filter=create_static_tool_filter(allowed_tool_names=["tavily_search"]),
    )
    memory = MCPServerStdio(
        {
            "command": "npx",
            "args": ["-y", "mcp-memory-libsql"],
            "env": {"LIBSQL_URL": f"file:./memory/{name}.db"},
        },
        client_session_timeout_seconds=TIMEOUT,
    )
    return [fetch, search, memory]
