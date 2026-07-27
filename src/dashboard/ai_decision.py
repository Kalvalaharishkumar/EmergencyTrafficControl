import streamlit as st


def show_ai_decision(roads):

    st.subheader("🧠 AI Decision Engine")

    # Highest score first
    roads = sorted(
        roads,
        key=lambda road: road.priority_score,
        reverse=True
    )

    selected = roads[0]

    confidence = 85

    if selected.emergency:
        confidence += 10

    if selected.congestion == "High":
        confidence += 3

    elif selected.congestion == "Very High":
        confidence += 5

    confidence = min(confidence, 99)

    st.success(f"✅ Selected Road : {selected.name}")

    st.metric(
        "🎯 Priority Score",
        f"{selected.priority_score:.1f}"
    )

    st.metric(
        "🤖 AI Confidence",
        f"{confidence}%"
    )

    st.progress(confidence / 100)

    st.markdown("### 📋 Decision Reason")

    reasons = []

    if selected.emergency:
        reasons.append("🚑 Emergency Vehicle Detected")

    reasons.append(f"🚗 Vehicle Count : {selected.vehicle_count}")
    reasons.append(f"📈 Congestion : {selected.congestion}")
    reasons.append(f"🎯 Priority Score : {selected.priority_score:.1f}")

    for reason in reasons:
        st.write(reason)

    st.markdown("---")

    st.markdown("### 🏆 AI Priority Ranking")

    for i, road in enumerate(roads, start=1):

        st.write(
            f"{i}. **{road.name}** — {road.priority_score:.1f}"
        )

    st.info(
        "The AI calculates a Dynamic Priority Score using vehicle count, congestion level, and emergency vehicle priority. The road with the highest score receives the green signal."
    )