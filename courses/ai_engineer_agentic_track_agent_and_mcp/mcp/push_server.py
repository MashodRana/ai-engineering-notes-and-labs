import logging
import os
import sys
from pathlib import Path

import httpx
from dotenv import load_dotenv
from mcp.server import MCPServer
from pydantic import BaseModel, Field

logging.basicConfig(level=logging.INFO, stream=sys.stderr)
logger = logging.getLogger("push_server")

load_dotenv(override=True)

BOT_TOKEN = os.getenv("BOT_TOKEN")
BOT_CHAT_ID = os.getenv("BOT_CHAT_ID")

mcp = MCPServer("push_server")


class PushModelArgs(BaseModel):
    message: str = Field(description="A brief message to push")


@mcp.tool()
async def send_push_notification(args: PushModelArgs) -> str:
    """Send push notification with given text to the chat box."""
    if not BOT_TOKEN or not BOT_CHAT_ID:
        raise ValueError("BOT_TOKEN or BOT_CHAT_ID is missing in environment.")

    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    logger.info("Requesting Telegram sendMessage...")

    async with httpx.AsyncClient() as client:
        resp = await client.post(
            url,
            json={"chat_id": BOT_CHAT_ID, "text": args.message},
        )
        resp.raise_for_status()

    logger.info("Telegram response: %s", resp.text)
    return "Notification sent"


if __name__ == "__main__":
    mcp.run(transport="stdio")
