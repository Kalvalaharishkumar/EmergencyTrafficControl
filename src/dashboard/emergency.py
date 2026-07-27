import streamlit as st


def show_emergency(roads):

    st.title("🚑 Emergency Dispatch Center")

    found = False

    for road in roads:

        if road.emergency:

            found = True

            st.error(f"""
### 🚨 {road.emergency_type}

📍 Location : {road.name}

🚦 Signal : {road.signal}

⏳ Waiting Time : {road.waiting_time} sec

🟢 Green Corridor : ACTIVE
""")

    if not found:

        st.success("✅ No Active Emergency Vehicles")