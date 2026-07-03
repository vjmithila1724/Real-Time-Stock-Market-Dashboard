import streamlit as st


def load_css():

    st.markdown("""
<style>

/* =======================================================
BACKGROUND
======================================================= */

.stApp{

    background:#F8FAFC;

}


/* =======================================================
MAIN CONTAINER
======================================================= */

.block-container{

    padding-top:2rem;
    padding-bottom:2rem;
    max-width:1400px;

}


/* =======================================================
SIDEBAR
======================================================= */

section[data-testid="stSidebar"]{

    background:#FFFFFF;
    border-right:1px solid #E5E7EB;

}

section[data-testid="stSidebar"] *{

    color:#111827;

}


/* =======================================================
HEADINGS
======================================================= */

h1{

    color:#111827;
    font-weight:700;

}

h2{

    color:#111827;

}

h3{

    color:#111827;

}


/* =======================================================
HERO CARD
======================================================= */

.hero-card{

    background:white;

    padding:28px;

    border-radius:18px;

    border:1px solid #E5E7EB;

    box-shadow:0 6px 20px rgba(0,0,0,.08);

    margin-bottom:20px;

}


/* =======================================================
METRIC CARD
======================================================= */

.metric-card{
    background:white;
    border:1px solid #E5E7EB;
    border-radius:18px;
    padding:18px;
    height:180px;
    box-shadow:0 3px 10px rgba(0,0,0,0.06);
    transition:all .25s ease;
}

.metric-card:hover{
    transform:translateY(-6px);
    box-shadow:0 12px 28px rgba(37,99,235,.18);
    border:1px solid #2563EB;
}


/* =======================================================
METRIC TEXT
======================================================= */

.metric-title{

    color:#6B7280;

    font-size:14px;

    font-weight:600;

}

.metric-value{

    font-size:30px;

    font-weight:700;

    color:#111827;

    margin-top:8px;

}

.metric-subtitle{

    color:#6B7280;

    font-size:13px;

    margin-top:10px;

}


/* =======================================================
BUTTONS
======================================================= */

.stButton>button{

    width:100%;

    height:42px;

    border-radius:10px;

    border:none;

    background:#2563EB;

    color:white;

    font-weight:600;

}

.stButton>button:hover{

    background:#1D4ED8;

}


/* =======================================================
INPUT BOX
======================================================= */

.stTextInput input{

    border-radius:10px;

}


/* =======================================================
SELECT BOX
======================================================= */

.stSelectbox div[data-baseweb="select"]{

    border-radius:10px;

}


/* =======================================================
EXPANDER
======================================================= */

.streamlit-expanderHeader{

    font-weight:600;

}


/* =======================================================
TABLES
======================================================= */

table{

    border-radius:12px;

}


/* =======================================================
FOOTER
======================================================= */

.footer{

    text-align:center;

    color:#6B7280;

    padding-top:20px;

}


/* =======================================================
METRICS
======================================================= */

div[data-testid="stMetric"]{

    background:white;

    border-radius:15px;

    border:1px solid #E5E7EB;

    padding:15px;

}


/* =======================================================
DIVIDER
======================================================= */

hr{

    border-top:1px solid #E5E7EB;

}

</style>
""", unsafe_allow_html=True)
