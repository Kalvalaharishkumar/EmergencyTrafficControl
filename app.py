import streamlit as st

from src.dashboard.home import show_home
from src.dashboard.ai import show_ai
from src.simulation.engine import SimulationEngine

st.set_page_config(
    page_title="AI Smart Emergency Mobility Platform",
    page_icon="🚑",
    layout="wide"
)

st.sidebar.title("🚑 Navigation")

page = st.sidebar.radio(
    "Select Module",
    [
        "🏠 Dashboard",
        "🤖 AI Prediction"
    ]
)

engine = SimulationEngine()
roads = engine.get_roads()

if page == "🏠 Dashboard":
    show_home()

elif page == "🤖 AI Prediction":
    show_ai(roads)