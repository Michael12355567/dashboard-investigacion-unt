"""Entrypoint for Streamlit Community Cloud. All visualizations are embedded locally."""
from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Investigación UNT | Investigación en cifras", layout="wide", initial_sidebar_state="collapsed", page_icon="📊")
st.markdown("""<style>
[data-testid="stHeader"], [data-testid="stSidebar"], [data-testid="stDecoration"] {display:none!important;}
[data-testid="stMainBlockContainer"], .block-container {padding:0!important; max-width:100%!important;}
[data-testid="stAppViewContainer"], .stApp {background:#f0f4fa;}
[data-testid="stVerticalBlock"] {gap:0!important;}
iframe {display:block; border:0; width:100%; height:calc(100vh - 8px)!important;}
</style>""", unsafe_allow_html=True)
html = (Path(__file__).resolve().parent / "index.html").read_text(encoding="utf-8")
components.html(html, height=910, scrolling=False)
