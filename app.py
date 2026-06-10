import streamlit as st

st.set_page_config(
    page_title="StatForge",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

from src.modules import descriptive, analysis, probability

PAGES = {
    "📐 Descriptive Statistics": descriptive.show,
    "🎲 Probability & Distributions": probability.show,
    "🔍 Quick Analysis": analysis.show,
}

st.sidebar.title("StatForge 📊")
st.sidebar.caption("A from-scratch statistics toolkit.")
st.sidebar.divider()

selection = st.sidebar.radio("Module", list(PAGES.keys()))
st.sidebar.divider()
st.sidebar.info(
    "All math is hand-coded in Python — no NumPy, no Pandas, no shortcuts."
)

PAGES[selection]()
