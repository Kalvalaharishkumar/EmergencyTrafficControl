import streamlit as st


def show_status_panel(roads):

    st.markdown("## 🚦 Traffic Control Room")

    green_road = None

    total = 0

    emergency = 0

    high = 0

    for road in roads:

        total += road.vehicle_count

        if road.emergency:
            emergency += 1

        if road.congestion in ["High", "Very High"]:
            high += 1

        if road.signal == "🟢 GREEN":
            green_road = road.name

    avg = total / len(roads)

    confidence = min(
        99,
        70 + high * 6 + emergency * 5
    )

    st.success(f"🟢 Active Signal : {green_road}")

    st.metric(
        "🚗 Total Vehicles",
        total
    )

    st.metric(
        "🚑 Emergency",
        emergency
    )

    st.metric(
        "📈 Avg Vehicles",
        round(avg)
    )

    st.metric(
        "🤖 AI Confidence",
        f"{confidence}%"
    )

    st.progress(confidence / 100)

    if emergency > 0:

        st.error(
            "Emergency Mode Active"
        )

    else:

        st.success(
            "Normal Traffic Flow"
        )

    st.info(
        "Next AI Decision in 10 sec"
    )