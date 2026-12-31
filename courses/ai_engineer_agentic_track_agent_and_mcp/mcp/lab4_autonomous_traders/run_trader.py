import asyncio
from contextlib import AsyncExitStack
from agents import Runner

from traders import Trader

async def main():
    name="Warren"
    trader = await Trader.create(name)

    user_query = """
        Review my current portfolio and account balance.
        Summarize my holdings and explain whether any action
        requires further research. Do not execute any trades.
    """
    result = await trader.run(user_query)

    print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())