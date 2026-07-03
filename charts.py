import plotly.graph_objects as go


def create_price_chart(history, stock_symbol):

    fig = go.Figure()

    fig.add_trace(

        go.Scatter(

            x=history.index,

            y=history["Close"],

            mode="lines",

            name="Closing Price",

            line=dict(

                color="#2563EB",

                width=5,

                shape="spline"

            ),

            fill="tozeroy",

            fillcolor="rgba(37,99,235,0.22)",

            hovertemplate=

            "<b>%{x}</b><br>" +

            "Price : <b>$%{y:.2f}</b>" +

            "<extra></extra>"

        )

    )

    fig.update_layout(

        title=dict(

            text=f"{stock_symbol} Price Trend",

            x=0.02,

            font=dict(

                size=22,

                color="#111827"

            )

        ),

        template="plotly_white",

        height=600,

        paper_bgcolor="white",

        plot_bgcolor="white",

        hovermode="x unified",

        margin=dict(

            l=20,

            r=20,

            t=60,

            b=20

        ),

        font=dict(

            family="Segoe UI",

            size=14,

            color="#111827"

        ),

        legend=dict(

            orientation="h",

            y=1.05,

            x=1,

            xanchor="right"

        )

    )

    fig.update_xaxes(

        showgrid=False,

        showline=False,

        zeroline=False,

        rangeslider_visible=False,

        tickfont=dict(size=12)

    )

    fig.update_yaxes(

        title="Price (USD)",

        gridcolor="#E5E7EB",

        showline=False,

        zeroline=False,

        tickfont=dict(size=12)

    )

    fig.update_traces(

        hoverlabel=dict(

            bgcolor="white",

            font_size=14,

            font_family="Segoe UI"

        )

    )

    return fig