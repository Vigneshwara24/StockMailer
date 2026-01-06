def top_and_poor_performers(prices, top_n=3):
    """
    Returns two lists: top gainers and top losers
    """
    # Filter out stocks with no data
    valid_prices = {s: data for s, data in prices.items() if data["change_pct"] is not None}

    # Sort by change_pct descending → top gainers
    sorted_stocks = sorted(valid_prices.items(), key=lambda x: x[1]["change_pct"], reverse=True)

    top_gainers = sorted_stocks[:top_n]
    top_losers = sorted_stocks[-top_n:]  # last n items → worst performers

    return top_gainers, top_losers
