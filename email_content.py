def create_email_body(prices, ipos, long_term, short_term, top_gainers, top_losers):

    html = """
    <html>
    <body style="font-family: Arial; background-color:#f5f7fa; padding:20px;">
      <h2 style="color:#1a73e8;">🇮🇳 Daily Indian Stock Market Report</h2>

      <h3>📊 Stock Prices</h3>
      <table border="1" cellpadding="8" cellspacing="0" style="border-collapse:collapse; background:white;">
        <tr style="background:#e8f0fe;">
          <th>Stock</th>
          <th>Price (₹)</th>
          <th>Change (%)</th>
        </tr>
    """

    for stock, data in prices.items():
        price = data["price"]
        change = data["change_pct"]

        color = "green" if change and change > 0 else "red"
        html += f"""
        <tr>
          <td>{stock}</td>
          <td>{price}</td>
          <td style="color:{color}; font-weight:bold;">{change}%</td>
        </tr>
        """

    html += "</table>"

    # IPO Section
    html += "<h3>🆕 Latest IPO Updates</h3><ul>"
    for ipo in ipos:
        html += f"<li>{ipo}</li>"
    html += "</ul>"

    # Long-term
    html += "<h3>📈 Long-Term Stocks</h3><ul>"
    for stock in long_term:
        html += f"<li>{stock}</li>"
    html += "</ul>"

    # Short-term
    html += "<h3>📉 Short-Term Stocks</h3><ul>"
    for stock in short_term:
        html += f"<li>{stock}</li>"
    html += "</ul>"

    # Top gainers
    html += "<h3 style='color:green;'>🔥 Top Gainers</h3><ul>"
    for stock, data in top_gainers:
        html += f"<li>{stock} : {data['change_pct']}%</li>"
    html += "</ul>"

    # Top losers
    html += "<h3 style='color:red;'>❄️ Top Losers</h3><ul>"
    for stock, data in top_losers:
        html += f"<li>{stock} : {data['change_pct']}%</li>"
    html += "</ul>"

    html += """
      <p style="font-size:12px; color:gray;">
        📌 This is an automated report. Please do your own research before investing.
      </p>
    </body>
    </html>
    """

    return html
