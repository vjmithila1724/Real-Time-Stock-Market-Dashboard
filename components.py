import streamlit as st


def section_title(title):
    st.markdown(f"## {title}")


def company_header(
    company_name,
    ticker,
    sector,
    industry,
    country,
    price,
    percent_change
):

    color = "#16A34A" if percent_change >= 0 else "#DC2626"
    arrow = "▲" if percent_change >= 0 else "▼"

    st.markdown(
        f"""
<div class="hero-card">

<h2 style="margin-bottom:8px;">
{company_name}
</h2>

<p style="color:#64748B;font-size:16px;">
{ticker} • {sector} • {industry} • {country}
</p>

<h1 style="margin-top:10px;">
{price}
</h1>

<p style="color:{color};font-size:18px;font-weight:bold;">
{arrow} {percent_change:.2f}%
</p>

</div>
""",
        unsafe_allow_html=True,
    )


def metric_card(title, value, icon="📊", subtitle="", color="#6B7280"):

    st.markdown(
        f"""
<div class="metric-card">

<div style="
font-size:15px;
color:#6B7280;
font-weight:600;
">
{icon} {title}
</div>

<div style="
font-size:36px;
font-weight:700;
margin-top:18px;
color:#111827;
">
{value}
</div>

<div style="
margin-top:22px;
font-size:14px;
color:{color};
">
{subtitle}
</div>

</div>
""",
        unsafe_allow_html=True,
    )

def info_card(title, items):

    st.markdown(f"### {title}")

    with st.container(border=True):

        for label, value in items:

            if label == "🌐 Website" and value != "N/A":

                st.markdown(
                    f"**{label}:** [{value}]({value})"
                )

            else:

                st.markdown(
                    f"**{label}:** {value}"
                )


def status_badge(text):

    st.success(text)