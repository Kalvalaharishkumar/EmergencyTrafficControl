import streamlit as st


def show_junction(roads):

    st.header("🗺️ Smart Four-Way Junction")

    road_map = {}

    for road in roads:
        road_map[road.name] = road

    north = road_map.get("North Road")
    east = road_map.get("East Road")
    south = road_map.get("South Road")
    west = road_map.get("West Road")

    st.text(f"""
                NORTH
                  {north.signal}
          🚗 {north.vehicle_count} Vehicles

WEST {west.signal} -------- 🚦 -------- {east.signal} EAST
🚗 {west.vehicle_count} Vehicles        🚗 {east.vehicle_count} Vehicles

          🚗 {south.vehicle_count} Vehicles
                  {south.signal}
                SOUTH
""")