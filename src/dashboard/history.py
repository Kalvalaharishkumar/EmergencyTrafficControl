import streamlit as st
import pandas as pd
from src.database.database import Database


def show_history():

    st.subheader("📜 Live Traffic History")

    try:

        db = Database()

        data = db.history()

        if not data:

            st.info("No traffic records found.")

            return

        df = pd.DataFrame(
            data,
            columns=[
                "Road",
                "Vehicles",
                "Congestion",
                "Signal",
                "Emergency",
                "Timestamp"
            ]
        )

        df["Emergency"] = df["Emergency"].apply(
            lambda x: "🚑 Yes" if x else "No"
        )

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

    except Exception as e:

        st.error(f"Database Error: {e}")