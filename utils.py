"""
utils.py

Formatting helper functions
used across the dashboard.
"""


# ==========================================================
# PRICE
# ==========================================================

def format_price(value):

    try:
        if value is None:
            return "N/A"

        return f"${float(value):,.2f}"

    except:
        return "N/A"


# ==========================================================
# MARKET CAP
# ==========================================================

def format_market_cap(value):

    try:

        if value is None:
            return "N/A"

        value = float(value)

        if value >= 1_000_000_000_000:
            return f"${value/1_000_000_000_000:.2f} T"

        if value >= 1_000_000_000:
            return f"${value/1_000_000_000:.2f} B"

        if value >= 1_000_000:
            return f"${value/1_000_000:.2f} M"

        return f"${value:,.0f}"

    except:
        return "N/A"


# ==========================================================
# VOLUME
# ==========================================================

def format_volume(value):

    try:

        if value is None:
            return "N/A"

        value = float(value)

        if value >= 1_000_000_000:
            return f"{value/1_000_000_000:.2f} B"

        if value >= 1_000_000:
            return f"{value/1_000_000:.2f} M"

        if value >= 1_000:
            return f"{value/1_000:.2f} K"

        return f"{int(value):,}"

    except:
        return "N/A"


# ==========================================================
# PERCENTAGE
# ==========================================================

def format_percentage(value):

    try:

        if value is None:
            return "N/A"

        return f"{float(value):.2f}%"

    except:
        return "N/A"


# ==========================================================
# GENERAL NUMBER
# ==========================================================

def format_number(value):

    try:

        if value is None:
            return "N/A"

        return f"{float(value):,.2f}"

    except:
        return "N/A"


# ==========================================================
# EMPLOYEES
# ==========================================================

def format_employees(value):

    try:

        if value is None:
            return "N/A"

        return f"{int(value):,}"

    except:
        return "N/A"


# ==========================================================
# CHANGE VALUE
# ==========================================================

def format_change(change):

    try:

        if change is None:
            return "N/A"

        if change >= 0:
            return f"+${change:.2f}"

        return f"-${abs(change):.2f}"

    except:
        return "N/A"


# ==========================================================
# CHANGE PERCENTAGE
# ==========================================================

def format_change_percent(percent):

    try:

        if percent is None:
            return "N/A"

        if percent >= 0:
            return f"+{percent:.2f}%"

        return f"{percent:.2f}%"

    except:
        return "N/A"