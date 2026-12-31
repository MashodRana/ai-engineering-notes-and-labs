from mcp.server.fastmcp import FastMCP

from market_simulator import get_stock_price as ms_get_stock_price
from market_data_provider import get_external_stock_price as yf_get_stock_price

mcp_server = FastMCP("DSE Market Simulator")


@mcp_server.tool()
async def get_stock_price(symbol: str):
    """
    provide static market price based on symbol.
    :param symbol:
    :return:
    """
    return ms_get_stock_price(symbol)


@mcp_server.tool()
async def get_external_stock_price(symbol: str):
    """
    Fetch the latest available price, currency, and name for a stock ticker via Yahoo Finance.

    Normalizes the ticker (e.g., ' aapl ' -> 'AAPL'). Intended for tickers supported by
    Yahoo Finance such as AAPL, MSFT, and NVDA—not for DSE tickers. Returns a structured
    dictionary with `ok`, `price`, `currency`, and `error` (INVALID_TICKER, NO_DATA, or
    PROVIDER_ERROR) on failure.
    :param symbol:
    :return:
    """
    return yf_get_stock_price(symbol)


if __name__ == "__main__":
    mcp_server.run(transport="stdio")
