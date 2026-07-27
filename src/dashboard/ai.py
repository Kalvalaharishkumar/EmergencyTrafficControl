import streamlit as st

from src.ai.predictor import TrafficPredictor


def show_ai(roads):

    st.header("🤖 AI Traffic Prediction")

    predictor = TrafficPredictor()

    for road in roads:

        prediction = predictor.predict(
            road.vehicle_count
        )

        st.info(f"""
### {road.name}

🚗 Vehicles : {road.vehicle_count}

🤖 AI Prediction : {prediction}
""")