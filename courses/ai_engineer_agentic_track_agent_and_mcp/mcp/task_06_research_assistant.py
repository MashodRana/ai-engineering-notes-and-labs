
import asyncio
import os

from agents.mcp import MCPServerStdio, MCPServerStdioParams


fetch_params: MCPServerStdioParams = {
    "command": "uvx",
    "args": ["mcp-server-fetch"]
}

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

target_url = "https://mashodrana.github.io/"
file_name = "research_note.md"


async def main():
    async with MCPServerStdio(fetch_params) as fetch_client:
        fetch_tools = await fetch_client.list_tools()
        fetch_tool = None
        for ft in fetch_tools:
            if ft.name == 'fetch':
                fetch_tool = ft
                break
        if fetch_tool is None:
            print("Fetch tools is not available in the MCP server")

        res = await fetch_client.call_tool(fetch_tool.name, {"url": target_url})
        if res.isError:
            print("Failed to call fetch tool.")
            return
        content_text = "\n".join(
            c.text for c in res.content
            if getattr(c, "type", None) == "text" and hasattr(c, "text")
        )

        if not content_text:
            print("Fetch returned no text content:", res.content)
            return

        async with MCPServerStdio(files_params) as fs_client:
            fs_tools = await fs_client.list_tools()
            wfs_tool = None
            for fst in fs_tools:
                if fst.name == 'write_file':
                    wfs_tool = fst
                    break
            if wfs_tool is None:
                print("Write file system tool is not available in the MCP server")

            file_path = os.path.join(sandbox_path, file_name)
            wfs_tool_res = await fs_client.call_tool(wfs_tool.name, {"path": file_path, "content": content_text})
            if wfs_tool_res.isError:
                print("Failed to write the content to the file.")


if __name__ == "__main__":
    asyncio.run(main())
