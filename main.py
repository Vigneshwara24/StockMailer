from stock_data import get_stock_prices
from email_content import create_email_body
from send_email import send_email
from ipo_data import get_latest_ipos
from stock_analysis import analyze_stocks
from performance import top_and_poor_performers

def start_app():
    indian_stocks = [
        "RELIANCE.NS", "IEX.NS", "TCS.NS", "INFY.NS", "HDFCBANK.NS", "TMPV.NS",
        "SBIN.NS", "ITC.NS", "TMCV.NS", "LT.NS", "BHARTIARTL.NS",
        "AXISBANK.NS", "NATCOPHARM.NS", "SOUTHBANK.NS", "IDFCFIRSTB.NS",
        "ZYDUSLIFE.NS", "POLYMED.NS", "ULTRACEMCO.NS", "WIPRO.NS", "POWERGRID.NS",
        "ONGC.NS", "NTPC.NS","CMSINFO.NS","WIPRO.NS","BSOFT.NS","KTKBANK.NS",
        "DRREDDY.NS","INDUSINDBK.NS","SUZLON.NS","HAL.NS","COCHINSHIP.NS","MAZDOCK.NS"
    ]

    # Stock prices + % change
    prices = get_stock_prices(indian_stocks)

    # IPO updates
    ipos = get_latest_ipos()

    # Analyze long-term / short-term
    long_term, short_term = analyze_stocks(prices)

    # Top gainers / losers
    top_gainers, top_losers = top_and_poor_performers(prices)

    # Create email
    email_body = create_email_body(prices, ipos, long_term, short_term, top_gainers, top_losers)

    # Send email
    send_email(email_body)

start_app()
