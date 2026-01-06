import yfinance as yf

def get_stock_prices(stock_symbols):
    """
    Returns a dictionary:
    {
        "RELIANCE.NS": {"price": 2924.5, "change_pct": 1.23},
        ...
    }
    """
    prices = {}

    for symbol in stock_symbols:
        stock = yf.Ticker(symbol)
        info = stock.info
        current_price = info.get("regularMarketPrice")
        prev_close = info.get("previousClose")

        # Calculate % change
        if current_price is not None and prev_close is not None:
            change_pct = round(((current_price - prev_close) / prev_close) * 100, 2)
        else:
            change_pct = None

        prices[symbol] = {
            "price": current_price,
            "change_pct": change_pct
        }

    return prices
