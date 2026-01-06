def analyze_stocks(prices):
    """
    Simple heuristic:
    - Long-term candidate = price >= 1000
    - Short-term candidate = price < 1000
    """
    long_term = []
    short_term = []

    for stock, data in prices.items():
        price = data.get("price")
        if price is None:
            continue
        if price >= 1000:
            long_term.append(stock)
        else:
            short_term.append(stock)

    return long_term, short_term
