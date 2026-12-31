from typing import List
import asyncio

from agents import add_trace_processor
from dotenv import load_dotenv

from traders import Trader
from tracers import LogTracer


load_dotenv(override=True)


names = ["Warren", "George", "Ray", "Cathie"]
lastnames = ["Patience", "Bold", "Systematic", "Crypto"]
user_query = """
Review my current portfolio and account balance.
Summarize my holdings and explain whether any action
requires further research. Do not execute any trades.
"""


def create_traders() -> List[Trader]:
    traders = []
    for name, lastname in zip(names, lastnames):
        traders.append(Trader(name, lastname))
    return traders


async def main():
    add_trace_processor(LogTracer())
    traders = create_traders()
    results = await asyncio.gather(
        *(t.run(user_query) for t in traders)
    )

    for trader, result in zip(traders, results):
        print(f"=== {trader.name} ===")
        print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())
