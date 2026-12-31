import yfinance as yf


def _err(ticker: str, code: str, message: str) -> dict:
    return {"ok": False, "ticker": ticker, "price": None, "currency": None, "error": {"code": code, "message": message}}


def get_external_stock_price(ticker: str) -> dict:
    symbol = (ticker or "").strip().upper()
    if not symbol:
        return _err("", "INVALID_TICKER", "Empty ticker")

    try:
        stock = yf.Ticker(symbol)
        hist = stock.history(period="5d")
        if hist.empty:
            return _err(symbol, "NO_DATA", "No data available")

        info = stock.info or {}
        return {
            "ok": True,
            "ticker": symbol,
            "name": info.get("shortName") or symbol,
            "price": round(float(hist["Close"].dropna().iloc[-1]), 2),
            "currency": info.get("currency") or getattr(stock.fast_info, "currency", None) or "USD",
            "error": None,
        }
    except Exception as e:
        return _err(symbol, "PROVIDER_ERROR", str(e))

