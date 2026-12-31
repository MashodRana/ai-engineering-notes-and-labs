STOCKS: dict = {
    "GP": {
        "symbol": "GP",
        "company": "Grameenphone Ltd.",
        "price": 233.20,
        "currency": "BDT",
    },
    "SQURPHARMA": {
        "symbol": "SQURPHARMA",
        "company": "Square Pharmaceuticals PLC.",
        "price": 213.40,
        "currency": "BDT",
    },
    "BATBC": {
        "symbol": "BATBC",
        "company": "British American Tobacco Bangladesh Company Limited",
        "price": 178.00,
        "currency": "BDT",
    },
}

def get_stock_price(symbol: str):
    """Retrieve a simulated DSE stock price in BDT by ticker symbol. This is static simulator data, not a live market quote."""
    normalized = symbol.strip().upper()
    if normalized in STOCKS:
        return STOCKS[normalized]

    return {
        "error": f"Stock symbol '{normalized}' not found.",
        "symbol": normalized,
        "available_symbols": list(STOCKS.keys()),
    }

if __name__ == "__main__":
    for ticker in ("GP", "squrpharma", "BATBC", "BRACBANK"):
        print(ticker, "->", get_stock_price(ticker))

