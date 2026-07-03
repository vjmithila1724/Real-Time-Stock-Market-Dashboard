import streamlit as st

from data import (
    get_stock_info,
    get_stock_history,
    get_price_change,
    get_market_status
)

from utils import (
    format_price,
    format_market_cap,
    format_volume,
    format_percentage,
    format_number,
    format_employees,
    format_change,
    format_change_percent
)

from components import (
    company_header,
    metric_card,
    info_card,
    section_title,
    status_badge
)

from charts import create_price_chart
from styles import load_css

# ==========================================================
# PAGE CONFIG
# ==========================================================

st.set_page_config(
    page_title="Real-Time Stock Market Analytics Dashboard",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

load_css()

# ==========================================================
# SIDEBAR
# ==========================================================

with st.sidebar:

    st.title("📈 Stock Dashboard")

    st.caption("Professional Analytics Platform")

    st.success("🟢 Live Market")
    st.caption("Real-time market insights")

    st.markdown("---")

    stock_symbol = st.text_input(
        "🔍 Search Stock",
        value="AAPL"
    ).upper()

    time_period = st.selectbox(
        "📅 Time Period",
        [
            "1 Month",
            "3 Months",
            "6 Months",
            "1 Year",
            "5 Years"
        ]
    )

    st.markdown("---")

    st.subheader("⭐ Quick Stocks")

    col1, col2 = st.columns(2)

    with col1:

        if st.button("🍎 AAPL"):
            stock_symbol = "AAPL"

        if st.button("🪟 MSFT"):
            stock_symbol = "MSFT"

        if st.button("🛒 AMZN"):
            stock_symbol = "AMZN"

    with col2:

        if st.button("🚗 TSLA"):
            stock_symbol = "TSLA"

        if st.button("🟩 NVDA"):
            stock_symbol = "NVDA"

        if st.button("🌐 GOOGL"):
            stock_symbol = "GOOGL"

    st.markdown("---")

    st.caption(
        "Powered by Yahoo Finance"
    )

# ==========================================================
# PERIOD MAP
# ==========================================================

period_map = {

    "1 Month": "1mo",

    "3 Months": "3mo",

    "6 Months": "6mo",

    "1 Year": "1y",

    "5 Years": "5y"

}

# ==========================================================
# FETCH DATA
# ==========================================================

info = get_stock_info(stock_symbol)

if info is None:

    st.error("Invalid Stock Symbol")

    st.stop()

history = get_stock_history(
    stock_symbol,
    period_map[time_period]
)

change, percent = get_price_change(info)

# ==========================================================
# HEADER
# ==========================================================

st.title("📈 Real-Time Stock Market Analytics Dashboard")

st.caption(
    "Live Stock Analysis • Financial Metrics • Interactive Charts"
)

st.markdown("")

st.divider()
# =========================
# COMPANY HERO CARD
# =========================
company_name = info.get("longName", stock_symbol)

sector = info.get("sector", "N/A")

industry = info.get("industry", "N/A")

country = info.get("country", "N/A")
company_icons = {
    "AAPL": "🍎",
    "MSFT": "🪟",
    "TSLA": "🚗",
    "NVDA": "🟩",
    "GOOGL": "🌐",
    "AMZN": "📦"
}

icon = company_icons.get(stock_symbol, "📈")

current = info.get("currentPrice", 0)
previous = info.get("previousClose", 0)

change = current - previous if previous else 0
percent = (change / previous * 100) if previous else 0

col1, col2 = st.columns([1, 5])

with col1:
    st.markdown(
        f"<div style='font-size:80px;text-align:center'>{icon}</div>",
        unsafe_allow_html=True
    )

with col2:
    st.markdown(f"## {company_name}")
    st.caption(f"{stock_symbol} • {sector} • {industry} • {country}")

    color = "green" if percent >= 0 else "red"

    st.markdown(
        f"<h1>{format_price(current)}</h1>",
        unsafe_allow_html=True
    )

    st.markdown(
        f"<h4 style='color:{color}'>{percent:+.2f}%</h4>",
        unsafe_allow_html=True
    )

st.divider()
# ==========================================================
# FINANCIAL OVERVIEW
# ==========================================================

section_title("📊 Financial Overview")

row1 = st.columns(4)

cards = [

    (
        "Current Price",
        format_price(info.get("currentPrice")),
        "💰",
        "Live Market Price"
    ),

    (
        "Previous Close",
        format_price(info.get("previousClose")),
        "📉",
        "Previous Session"
    ),

    (
        "Open Price",
        format_price(info.get("open")),
        "🔓",
        "Today's Open"
    ),

    (
        "Day High",
        format_price(info.get("dayHigh")),
        "📈",
        "Highest Today"
    )

]

for col, card in zip(row1, cards):

    with col:

        metric_card(*card)

row2 = st.columns(4)

cards = [

    (
        "Day Low",
        format_price(info.get("dayLow")),
        "📉",
        "Lowest Today"
    ),

    (
        "Volume",
        format_volume(info.get("volume")),
        "📦",
        "Shares Traded"
    ),

    (
        "Market Cap",
        format_market_cap(
            info.get("marketCap")
        ),
        "💹",
        "Company Value"
    ),

    (
        "P/E Ratio",
        format_number(
            info.get("trailingPE")
        ),
        "📊",
        "Valuation"
    )

]

for col, card in zip(row2, cards):

    with col:

        metric_card(*card)

row3 = st.columns(4)

cards = [

    (
        "EPS",
        format_number(
            info.get("trailingEps")
        ),
        "💵",
        "Earnings"
    ),

    (
        "52 Week High",
        format_price(
            info.get("fiftyTwoWeekHigh")
        ),
        "📅",
        "Annual High"
    ),

    (
        "52 Week Low",
        format_price(
            info.get("fiftyTwoWeekLow")
        ),
        "📅",
        "Annual Low"
    ),

    (
        "Beta",
        format_number(
            info.get("beta")
        ),
        "📈",
        "Volatility"
    )

]

for col, card in zip(row3, cards):

    with col:

        metric_card(*card)

st.divider()

# ==========================================================
# PRICE CHART
# ==========================================================

section_title("📈 Stock Price Performance")

fig = create_price_chart(
    history,
    stock_symbol
)

st.plotly_chart(
    fig,
    use_container_width=True,
    config={
        "displaylogo": False
    }
)

st.divider()
# ==========================================================
# PERFORMANCE SUMMARY
# ==========================================================

section_title("📊 Performance Summary")

left, right = st.columns(2)

with left:

    dividend = info.get("dividendYield")

    if dividend is not None:
        dividend = dividend * 100

    summary_cards = st.columns(2)

    with summary_cards[0]:
        metric_card(
            "Today's Change",
            format_change(change),
            "📈",
            format_change_percent(percent),
            "#16A34A" if percent >= 0 else "#DC2626"
        )

    with summary_cards[1]:
        metric_card(
            "Average Volume",
            format_volume(info.get("averageVolume")),
            "📦",
            "90-Day Average"
        )

    summary_cards2 = st.columns(2)

    with summary_cards2[0]:
        metric_card(
            "Dividend Yield",
            format_percentage(dividend),
            "💵",
            "Annual Dividend"
        )

    with summary_cards2[1]:
        metric_card(
            "Beta",
            format_number(info.get("beta")),
            "📊",
            "Risk Indicator"
        )

with right:

    info_card(
        "🏢 Company Information",
        [

            (
                "🌐 Website",
                info.get("website", "N/A")
            ),

            (
                "🌍 Country",
                info.get("country", "N/A")
            ),

            (
                "🏭 Sector",
                info.get("sector", "N/A")
            ),

            (
                "💼 Industry",
                info.get("industry", "N/A")
            ),

            (
                "👥 Employees",
                format_employees(
                    info.get("fullTimeEmployees")
                )
            )

        ]
    )

st.divider()

# ==========================================================
# BUSINESS SUMMARY
# ==========================================================

section_title("📝 Business Summary")

summary = info.get(
    "longBusinessSummary",
    "Business Summary Not Available."
)

with st.expander(
    "📖 Read Company Overview"
):

    st.write(summary)

st.divider()

# ==========================================================
# FOOTER
# ==========================================================

st.markdown("---")

st.markdown(
"""
<div style="text-align:center;padding:20px;">

<h3>📈 Real-Time Stock Market Analytics Dashboard</h3>

<p style="font-size:16px;color:#6B7280;">
Built with Python • Streamlit • Plotly • Yahoo Finance
</p>

<p style="font-size:15px;">
Developed by <b>V J Mithila</b>
</p>

<p style="color:#9CA3AF;">
© 2026
</p>

</div>
""",
unsafe_allow_html=True
)