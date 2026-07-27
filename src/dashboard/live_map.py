import streamlit as st


def signal_color(signal):

    if "GREEN" in signal:
        return "🟢"

    elif "YELLOW" in signal:
        return "🟡"

    return "🔴"


def show_live_map(roads):

    st.subheader("🌆 Smart City Junction")

    if len(roads) < 4:
        st.warning("Need 4 roads for junction visualization.")
        return

    north = roads[0]
    east = roads[1]
    south = roads[2]
    west = roads[3]

    st.markdown(
        f"""
<div style="text-align:center;font-size:20px;">

<b>{north.name}</b><br>

🚗 × {north.vehicle_count}<br>

{signal_color(north.signal)}

<br><br>

<table style="margin:auto;border-collapse:collapse;">

<tr>

<td align="center" width="220">

<b>{west.name}</b><br>

🚗 × {west.vehicle_count}<br>

{signal_color(west.signal)}

</td>

<td width="140">

🏙️

</td>

<td align="center" width="220">

<b>{east.name}</b><br>

🚗 × {east.vehicle_count}<br>

{signal_color(east.signal)}

</td>

</tr>

</table>

<br>

<b>{south.name}</b><br>

🚗 × {south.vehicle_count}<br>

{signal_color(south.signal)}

</div>
""",
        unsafe_allow_html=True
    )