import streamlit as st
from pathlib import Path

st.set_page_config(
    page_title="Quant Developer Mastery Planner",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Clean Streamlit chrome for fullscreen HTML experience
st.markdown("""
<style>
    #MainMenu, footer, header {visibility: hidden;}
    .stApp {background-color: #09090B;}
    [data-testid="stAppViewBlockContainer"] {padding: 0 !important; max-width: 100% !important;}
    .block-container {padding: 0 !important; max-width: 100% !important;}
    [data-testid="stVerticalBlock"] {gap: 0 !important;}
    iframe {border: none !important; width: 100% !important;}
</style>
""", unsafe_allow_html=True)

# Load HTML
html_path = Path(__file__).parent / "quant_planner.html"
html_content = html_path.read_text(encoding="utf-8")

# Render full-height embedded HTML
# localStorage persists in the browser per-origin, so progress
# is retained across sessions on the same device/browser
st.components.v1.html(html_content, height=920, scrolling=True)
