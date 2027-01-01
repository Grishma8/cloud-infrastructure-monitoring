from streamlit_autorefresh import st_autorefresh
import csv
import os
import streamlit as st
import pandas as pd
import plotly.express as px

from monitor import get_system_metrics
from network import check_network


# Page configuration
st.set_page_config(
    page_title="Cloud Infrastructure Monitor",
    page_icon="☁️",
    layout="wide"
)

# Refresh dashboard every 10 seconds
st_autorefresh(
    interval=10000,
    key="dashboard_refresh"
)


# Dashboard title
st.title("☁️ Cloud Infrastructure Monitoring Dashboard")

st.caption("Real-time system health and network monitoring")

st.divider()


# Collect system information
metrics = get_system_metrics()

# Collect network information
network = check_network()


# Display system metrics
st.subheader("System Performance")

col1, col2, col3 = st.columns(3)

col1.metric(
    "CPU Usage",
    f"{metrics['cpu']}%"
)

col2.metric(
    "RAM Usage",
    f"{metrics['ram']}%"
)

col3.metric(
    "Disk Usage",
    f"{metrics['disk']}%"
)


st.divider()


# Network information
st.subheader("Network Health")

col4, col5 = st.columns(2)

col4.metric(
    "Connection Status",
    network["status"]
)

latency = network["latency"]

col5.metric(
    "Network Response Time",
    f"{latency} ms" if latency is not None else "N/A"
)


st.divider()


# Infrastructure health
st.subheader("Infrastructure Health")

if (
    metrics["cpu"] > 85
    or metrics["ram"] > 85
    or metrics["disk"] > 90
    or network["status"] == "Disconnected"
):
    st.error("Warning: Infrastructure needs attention!")

else:
    st.success("System is Healthy")


st.divider()


# Resource utilization chart
st.subheader("Resource Utilization")

data = pd.DataFrame({
    "Resource": ["CPU", "RAM", "Disk"],
    "Usage (%)": [
        metrics["cpu"],
        metrics["ram"],
        metrics["disk"]
    ]
})

fig = px.bar(
    data,
    x="Resource",
    y="Usage (%)",
    title="System Resource Usage",
    range_y=[0, 100]
)

st.plotly_chart(fig, use_container_width=True)


# Refresh button
if st.button("Refresh Monitoring Data"):
    st.rerun()


st.caption("Developed using Python, Streamlit, Plotly and psutil")
# Save monitoring history

os.makedirs("logs", exist_ok=True)

file_path = "logs/system_metrics.csv"

file_exists = os.path.isfile(file_path)

with open(file_path, "a", newline="") as file:

    writer = csv.writer(file)

    if not file_exists:
        writer.writerow([
            "Timestamp",
            "CPU",
            "RAM",
            "Disk",
            "Network Status",
            "Latency"
        ])

    writer.writerow([
        metrics["timestamp"],
        metrics["cpu"],
        metrics["ram"],
        metrics["disk"],
        network["status"],
        network["latency"]
    ])


# Historical Monitoring Data

st.divider()

st.subheader("Historical System Monitoring")

if os.path.exists("logs/system_metrics.csv"):

    history = pd.read_csv("logs/system_metrics.csv")

    # Display latest 100 records
    history = history.tail(100)

    history["Timestamp"] = pd.to_datetime(
        history["Timestamp"]
    )

    fig_history = px.line(
        history,
        x="Timestamp",
        y=["CPU", "RAM", "Disk"],
        title="System Resource Usage Over Time"
    )

    st.plotly_chart(
        fig_history,
        use_container_width=True
    )

else:
    st.info("No monitoring history available.")

st.subheader("Infrastructure Alerts")

alerts = []

if metrics["cpu"] > 85:
    alerts.append("High CPU usage!")

if metrics["ram"] > 85:
    alerts.append("High RAM usage!")

if metrics["disk"] > 90:
    alerts.append("Low disk space!")

if network["status"] == "Disconnected":
    alerts.append("Network unavailable!")

if alerts:
    for alert in alerts:
        st.warning(alert)
else:
    st.success("No infrastructure alerts detected.")

