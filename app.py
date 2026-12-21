
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import os

st.set_page_config(
    page_title="Smart Agriculture Monitoring",
    page_icon="🌱",
    layout="wide"
)

st.title("🌱 IoT Smart Agriculture Monitoring System")
st.caption("Simulated IoT sensor monitoring and automated irrigation")

# Load sensor data
sensor_file = "data/sensor_data.csv"
processed_file = "outputs/processed_sensor_data.csv"
irrigation_file = "outputs/irrigation_logs.csv"
alerts_file = "outputs/alerts.csv"

if not os.path.exists(sensor_file):
    st.error("Sensor dataset not found. Run the sensor simulator first.")
    st.stop()

data = pd.read_csv(sensor_file)

if os.path.exists(processed_file):
    processed = pd.read_csv(processed_file)
else:
    processed = data.copy()

if os.path.exists(irrigation_file):
    irrigation = pd.read_csv(irrigation_file)
else:
    irrigation = pd.DataFrame()

if os.path.exists(alerts_file):
    alerts = pd.read_csv(alerts_file)
else:
    alerts = pd.DataFrame()

# Latest reading
latest = data.iloc[-1]

st.subheader("Latest Sensor Readings")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Soil Moisture",
    f"{latest['Soil_Moisture']:.2f}%"
)

col2.metric(
    "Temperature",
    f"{latest['Temperature']:.2f} °C"
)

col3.metric(
    "Humidity",
    f"{latest['Humidity']:.2f}%"
)

col4.metric(
    "Light Intensity",
    f"{latest['Light_Intensity']:.2f} lux"
)

st.divider()

# Field summary
st.subheader("Agricultural Condition Summary")

if "Field_Status" in processed.columns:
    healthy = (processed["Field_Status"] == "Healthy").sum()
    attention = (
        processed["Field_Status"] == "Needs Attention"
    ).sum()

    col1, col2 = st.columns(2)

    col1.metric("Healthy Readings", int(healthy))
    col2.metric("Readings Needing Attention", int(attention))

# Sensor charts
st.subheader("Sensor Monitoring Charts")

fig, axes = plt.subplots(2, 2, figsize=(14, 8))

axes[0, 0].plot(data["Soil_Moisture"])
axes[0, 0].set_title("Soil Moisture (%)")

axes[0, 1].plot(data["Temperature"])
axes[0, 1].set_title("Temperature (°C)")

axes[1, 0].plot(data["Humidity"])
axes[1, 0].set_title("Humidity (%)")

axes[1, 1].plot(data["Light_Intensity"])
axes[1, 1].set_title("Light Intensity (lux)")

plt.tight_layout()
st.pyplot(fig)
plt.close(fig)

st.divider()

# Irrigation information
st.subheader("Automatic Irrigation Monitoring")

if not irrigation.empty:
    latest_irrigation = irrigation.iloc[-1]

    st.metric(
        "Latest Irrigation Status",
        latest_irrigation["Irrigation_Status"]
    )

    total_water = irrigation["Water_Usage_Liters"].sum()

    st.metric(
        "Estimated Water Usage",
        f"{total_water:.2f} Liters"
    )

    st.dataframe(irrigation.tail(10), use_container_width=True)

# Alerts
st.subheader("Agricultural Alerts")

if not alerts.empty:
    st.metric("Total Alerts", len(alerts))
    st.dataframe(alerts.tail(20), use_container_width=True)
else:
    st.success("No agricultural alerts detected.")

# Raw sensor data
with st.expander("View Complete Sensor Dataset"):
    st.dataframe(data, use_container_width=True)

st.success("Smart Agriculture Dashboard Loaded Successfully!")
