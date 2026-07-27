import streamlit as st
import pandas as pd
import plotly.express as px

from src.database.database import Database


def show_analytics(roads):

    st.header("📊 Traffic Analytics")

    data = {

        "Road": [],
        "Vehicles": []

    }

    for road in roads:

        data["Road"].append(road.name)

        data["Vehicles"].append(road.vehicle_count)

    df = pd.DataFrame(data)

    fig = px.bar(

        df,

        x="Road",

        y="Vehicles",

        color="Vehicles",

        text="Vehicles",

        title="Current Traffic"

    )

    st.plotly_chart(fig, use_container_width=True)

    st.divider()

    st.subheader("🗂 Last 10 Traffic Cycles")

    db = Database()

    history = db.history()

    if history:

        history_df = pd.DataFrame(

            history,

            columns=[
                "Road",
                "Vehicles",
                "Congestion",
                "Signal",
                "Emergency",
                "Time"
            ]

        )

        st.dataframe(
            history_df,
            use_container_width=True
        )

    else:

        st.info("No history available yet.")