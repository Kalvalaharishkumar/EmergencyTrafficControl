import streamlit as st
from datetime import datetime, timedelta


def show_event_log(roads):

    st.subheader("📜 Live Event Log")

    events = []

    current_time = datetime.now()

    offset = 0

    for road in roads:

        event_time = (
            current_time +
            timedelta(seconds=offset)
        ).strftime("%H:%M:%S")

        events.append(
            f"{event_time} | 📊 Traffic Updated ({road.vehicle_count} vehicles)"
        )

        offset += 2

        if road.signal == "🟢 GREEN":

            event_time = (
                current_time +
                timedelta(seconds=offset)
            ).strftime("%H:%M:%S")

            events.append(
                f"{event_time} | 🤖 AI selected {road.name} for GREEN signal"
            )

            offset += 2

        if road.emergency:

            event_time = (
                current_time +
                timedelta(seconds=offset)
            ).strftime("%H:%M:%S")

            events.append(
                f"{event_time} | 🚑 {road.emergency_type} detected on {road.name}"
            )

            offset += 2

            event_time = (
                current_time +
                timedelta(seconds=offset)
            ).strftime("%H:%M:%S")

            events.append(
                f"{event_time} | 🟢 Emergency Green Corridor Activated"
            )

            offset += 2

        event_time = (
            current_time +
            timedelta(seconds=offset)
        ).strftime("%H:%M:%S")

        events.append(
            f"{event_time} | 💾 Database Updated"
        )

        offset += 2

    for event in events:

        st.info(event)