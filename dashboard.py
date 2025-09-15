import streamlit as st
import requests
import pandas as pd
import time
import random

# FastAPI endpoint
API_URL = "http://192.168.40.178:8080/predict"

st.set_page_config(page_title="Industrial Fault Dashboard", layout="wide")
st.title("📊 Industrial Machine Fault Detection Dashboard")

# Placeholder for live data
if "data_log" not in st.session_state:
    st.session_state["data_log"] = pd.DataFrame(
        columns=["time", "temperature", "mean_temperature", "vibration", "rms_vibration", "pressure", "prediction"]
    )

# Sidebar control
st.sidebar.header("⚙️ Controls")
refresh_rate = st.sidebar.slider("Refresh every (seconds)", 1, 10, 2)

# Prediction → Status mapping
status_map = {
    0: "✅ Pump is Healthy (No maintenance required)",
    1: "⚠️ Pump needs Maintenance (Fault A detected)",
    2: "❌ Pump Critical! Immediate Maintenance (Fault B detected)",
    "API Down": "🚨 API not reachable"
}

# Live data fetching loop
placeholder = st.empty()

while True:
    # Simulated IoT data request (replace with real sensor if available)
    sensor_data = {
        "temperature": round(60 + 40 * (0.5 - time.time() % 1), 2),
        "mean_temperature": round(65 + 35 * (0.5 - time.time() % 1), 2),   # New feature
        "vibration": round(0.01 + 0.1 * (0.5 - time.time() % 1), 4),
        "rms_vibration": round(0.02 + 0.08 * (0.5 - time.time() % 1), 4),  # New feature
        "pressure": round(95 + 15 * (0.5 - time.time() % 1), 2)
    }

    try:
        response = requests.post(API_URL, json=sensor_data)
        prediction = response.json().get("prediction", "N/A")
    except:
        prediction = "API Down"

    # Convert prediction to readable message
    status_message = status_map.get(prediction, "Unknown Status")

    # Log data
    new_row = {
        "time": pd.Timestamp.now(),
        **sensor_data,
        "prediction": prediction
    }
    st.session_state["data_log"] = pd.concat([st.session_state["data_log"], pd.DataFrame([new_row])], ignore_index=True)

    # Display dashboard
    with placeholder.container():
        col1, col2 = st.columns(2)

        with col1:
            st.subheader("📍 Latest Sensor Reading")
            st.json(new_row)

            st.subheader("🛠 Pump Maintenance Status")
            st.write(status_message)

            st.subheader("⚡ Predictions over Time")
            st.line_chart(st.session_state["data_log"].set_index("time")["prediction"])

        with col2:
            st.subheader("🌡 Temperature Trend")
            st.line_chart(st.session_state["data_log"].set_index("time")["temperature"])

            st.subheader("📈 Vibration Trend")
            st.line_chart(st.session_state["data_log"].set_index("time")["vibration"])

            st.subheader("🌡 Mean Temperature Trend")
            st.line_chart(st.session_state["data_log"].set_index("time")["mean_temperature"])

            st.subheader("📊 RMS Vibration Trend")
            st.line_chart(st.session_state["data_log"].set_index("time")["rms_vibration"])

            st.subheader("🛠 Pressure Trend")
            st.line_chart(st.session_state["data_log"].set_index("time")["pressure"])

    time.sleep(refresh_rate)
