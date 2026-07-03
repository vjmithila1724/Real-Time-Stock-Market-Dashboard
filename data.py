"""
data.py

Handles all Yahoo Finance API operations.
"""

import yfinance as yf


# ==========================================================
# FETCH COMPANY INFORMATION
# ==========================================================

def get_stock_info(stock_symbol):
    """
    Returns company information.
    """

    try:

        stock = yf.Ticker(stock_symbol)

        info = stock.info

        if not info:
            return None

        return info

    except Exception:

        return None


# ==========================================================
# FETCH HISTORICAL STOCK DATA
# ==========================================================

def get_stock_history(stock_symbol, period="6mo"):
    """
    Returns historical stock price data.
    """

    try:

        stock = yf.Ticker(stock_symbol)

        history = stock.history(period=period)

        return history

    except Exception:

        return None


# ==========================================================
# COMPANY LOGO
# ==========================================================

def get_company_logo(info):
    """
    Returns company logo URL.
    """

    website = info.get("website")

    if not website:
        return None

    try:

        website = website.replace("https://", "")
        website = website.replace("http://", "")
        website = website.split("/")[0]

        logo = f"https://logo.clearbit.com/{website}"

        return logo

    except Exception:

        return None


# ==========================================================
# PRICE CHANGE
# ==========================================================

def get_price_change(info):
    """
    Returns today's price change and percentage.
    """

    try:

        current = info.get("currentPrice")
        previous = info.get("previousClose")

        if current is None or previous is None:
            return 0, 0

        change = current - previous

        percent = (change / previous) * 100

        return change, percent

    except Exception:

        return 0, 0


# ==========================================================
# MARKET STATUS
# ==========================================================

def get_market_status():
    """
    Placeholder market status.

    (Can later be upgraded using exchange timings.)
    """

    return "🟢 Live Market"