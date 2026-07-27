import streamlit as st


def show_control_center(roads):

    st.header("🖥 Smart Traffic Control Center")

    total = sum(r.vehicle_count for r in roads)
    emergency = sum(1 for r in roads if r.emergency)
    green = next((r.name for r in roads if r.signal == "🟢 GREEN"), "None")
    avg = round(total / len(roads), 1)

    congestion_score = 0

    for r in roads:

        if r.congestion == "Low":
            congestion_score += 1

        elif r.congestion == "Medium":
            congestion_score += 2

        elif r.congestion == "High":
            congestion_score += 3

        else:
            congestion_score += 4

    if congestion_score <= 6:
        health = "🟢 Excellent"

    elif congestion_score <= 10:
        health = "🟡 Moderate"

    else:
        health = "🔴 Heavy"

    c1, c2 = st.columns(2)

    with c1:

        st.metric("🚦 Active Green Signal", green)

        st.metric("🚗 Total Vehicles", total)

        st.metric("📈 Average Vehicles", avg)

    with c2:

        st.metric("🚑 Emergencies", emergency)

        st.metric("🧠 AI Status", "ONLINE")

        st.metric("💾 Database", "CONNECTED")

    st.progress(min(congestion_score / 16, 1.0))

    st.success(f"System Health : {health}")

    if emergency > 0:
        st.error("Emergency Response Mode Active")
    else:
        st.info("Normal Traffic Operation")