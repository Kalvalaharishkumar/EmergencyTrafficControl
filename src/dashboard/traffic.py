import streamlit as st

from src.simulation.engine import SimulationEngine


def show_traffic():

    st.title("🚦 Live Traffic Dashboard")

    engine = SimulationEngine()

    roads = engine.get_roads()

    col1, col2 = st.columns(2)

    for i, road in enumerate(roads):

        column = col1 if i % 2 == 0 else col2

        with column:

            st.info(f"""
### 🛣️ {road.name}

🚗 Vehicles : {road.vehicle_count}

📈 Congestion : {road.congestion}

🚦 Signal : {road.signal}
""")

            if road.emergency:

                st.error(f"🚨 {road.emergency_type} Detected")

                st.success("🟢 Green Corridor Activated")

            elif road.signal == "🟢 GREEN":

                st.success("✅ Traffic Moving")

            else:

                st.warning("⏳ Vehicles Waiting")