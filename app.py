import streamlit as st
from pathlib import Path

st.set_page_config(
    page_title="Quant Dev Mastery Planner",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown("""
<style>
    #MainMenu, footer, header {visibility: hidden;}
    .stApp {background-color: #08090D;}
    [data-testid="stAppViewBlockContainer"],
    .block-container {padding: 0 !important; max-width: 100% !important;}
    [data-testid="stVerticalBlock"] {gap: 0 !important;}
    iframe {border: none !important; width: 100% !important;}
</style>
""", unsafe_allow_html=True)

html_path = Path(__file__).parent / "quant_planner.html"
html_content = html_path.read_text(encoding="utf-8")

# Full viewport height embedding
st.components.v1.html(html_content, height=920, scrolling=True)
