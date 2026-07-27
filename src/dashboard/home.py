import streamlit as st
from streamlit_autorefresh import st_autorefresh

from src.simulation.engine import SimulationEngine

from src.dashboard.live_map import show_live_map
from src.dashboard.status_panel import show_status_panel
from src.dashboard.control_center import show_control_center
from src.dashboard.analytics import show_analytics
from src.dashboard.ai_decision import show_ai_decision
from src.dashboard.history import show_history
from src.dashboard.event_log import show_event_log


def show_home():

    # ==========================================
    # AUTO REFRESH
    # ==========================================

    st_autorefresh(
        interval=10000,
        key="traffic_refresh"
    )

    # ==========================================
    # GENERATE LIVE TRAFFIC
    # ==========================================

    engine = SimulationEngine()
    roads = engine.get_roads()

    # ==========================================
    # PAGE HEADER
    # ==========================================

    st.set_page_config(
        page_title="AI Smart Emergency Mobility Platform",
        layout="wide"
    )

    st.title("🚑 AI Smart Emergency Mobility Platform")

    st.markdown(
        """
### Intelligent Traffic Management using Artificial Intelligence

📍 Live City Simulation • 🚦 Adaptive Signal Control • 🚑 Emergency Green Corridor • 🤖 AI Decision Engine
"""
    )

    st.divider()

    # ==========================================
    # TOP METRICS
    # ==========================================

    total_vehicles = sum(
        road.vehicle_count for road in roads
    )

    emergency_count = sum(
        1 for road in roads if road.emergency
    )

    busy_roads = sum(
        1
        for road in roads
        if road.congestion in ["High", "Very High"]
    )

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "🚗 Total Vehicles",
            total_vehicles
        )

    with col2:
        st.metric(
            "🚑 Emergencies",
            emergency_count
        )

    with col3:
        st.metric(
            "🚦 Busy Roads",
            busy_roads
        )

    with col4:
        st.metric(
            "🛣 Total Roads",
            len(roads)
        )

    st.divider()

    # ==========================================
    # LIVE ROAD STATUS
    # ==========================================

    st.header("🚦 Live Road Monitoring")

    left, right = st.columns(2)

    for index, road in enumerate(roads):

        column = left if index % 2 == 0 else right

        with column:

            st.info(
                f"""
### 🛣 {road.name}

🚗 Vehicles : **{road.vehicle_count}**

📈 Congestion : **{road.congestion}**

🚦 Signal : **{road.signal}**

⏱ Green Time : **{road.green_time} sec**

⌛ Remaining Time : **{road.remaining_time} sec**
"""
            )

            if road.emergency:

                st.error(
                    f"🚑 {road.emergency_type} Detected"
                )

                st.success(
                    "🟢 Emergency Green Corridor Activated"
                )

            elif road.signal == "🟢 GREEN":

                st.success(
                    "🤖 AI Selected This Road"
                )

            else:

                st.warning(
                    "⏳ Waiting for Signal"
                )

    st.divider()

    # ==========================================
    # SMART JUNCTION + STATUS
    # ==========================================

    st.header("🛰 AI Traffic Control Center")

    left, right = st.columns([2, 1])

    with left:

        show_live_map(roads)

    with right:

        show_status_panel(roads)

    st.divider()

    # ==========================================
    # CONTROL CENTER
    # ==========================================

    show_control_center(roads)

    st.divider()

    # ==========================================
    # ANALYTICS
    # ==========================================

    left, right = st.columns([2, 1])

    with left:

        show_analytics(roads)

    with right:

        show_ai_decision(roads)

    st.divider()

    # ==========================================
    # DATABASE HISTORY
    # ==========================================

    show_history()

    st.divider()

    # ==========================================
    # LIVE EVENT LOG
    # ==========================================

    show_event_log(roads)

    st.divider()

    # ==========================================
    # FOOTER
    # ==========================================

    st.success(
        "🟢 Live Simulation Running (Updates Every 10 Seconds)"
    )

    f1, f2, f3 = st.columns(3)

    with f1:

        st.info("🤖 AI Decision Engine")

    with f2:

        st.info("🚑 Emergency Green Corridor")

    with f3:

        st.info("💾 SQLite Database Logging")

    st.caption(
        "© 2026 AI Smart Emergency Mobility Platform | Developed by  @KALVALA HARISH KUMAR|EEE|IARE"
    )