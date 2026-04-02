import streamlit as st
from pathlib import Path

st.set_page_config(
    page_title="Quant Developer Mastery Planner",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Hide Streamlit default UI for cleaner look
st.markdown("""
<style>
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    .stApp {background-color: #06080C;}
    .block-container {padding: 0 !important; max-width: 100% !important;}
    iframe {border: none !important;}
</style>
""", unsafe_allow_html=True)

# Load and render the HTML planner
html_path = Path(__file__).parent / "quant_planner.html"
html_content = html_path.read_text(encoding="utf-8")

st.components.v1.html(html_content, height=900, scrolling=True)
