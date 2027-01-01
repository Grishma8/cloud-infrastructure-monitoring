
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import os
import csv

from datetime import datetime
from streamlit_autorefresh import st_autorefresh

from monitor import get_system_metrics
from network import check_network


# ==================================================
# 1. PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="InfraMonitor | Dashboard",
    page_icon="☁️",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==================================================
# 2. CUSTOM DESIGN
# ==================================================

st.markdown("""
<style>

.stApp {
    background-color: #0b1120;
    color: #e2e8f0;
}

[data-testid="stSidebar"] {
    background-color: #111827;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

h1, h2, h3 {
    color: #f8fafc;
}

[data-testid="stMetric"] {
    background-color: #172235;
    border: 1px solid #29384f;
    padding: 18px;
    border-radius: 12px;
}

[data-testid="stMetricLabel"] {
    color: #94a3b8;
}

[data-testid="stMetricValue"] {
    color: #f8fafc;
}

div.stButton > button {
    background-color: #2563eb;
    color: white;
    border-radius: 8px;
    border: none;
}

hr {
    border-color: #29384f;
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# 3. FILE CONFIGURATION
# ==================================================

os.makedirs("logs", exist_ok=True)

METRICS_FILE = "logs/system_metrics.csv"
ALERTS_FILE = "logs/alert_history.csv"


# ==================================================
# 4. SIDEBAR
# ==================================================

with st.sidebar:

    st.title("☁️ InfraMonitor")

    st.caption("Infrastructure Monitoring Platform")

    st.divider()

    st.subheader("Environment")

    st.success("Monitoring Active")

    st.info("Local Windows System")

    st.write("**Refresh Interval:** 10 seconds")

    st.write("**Monitoring Services**")
    st.write("- CPU Monitoring")
    st.write("- RAM Monitoring")
    st.write("- Disk Monitoring")
    st.write("- Network Connectivity")

    st.divider()

    st.write("**Application Version:** 2.0")

    st.caption("Python | Streamlit | Plotly | Psutil")


# ==================================================
# 5. AUTOMATIC REFRESH
# ==================================================

st_autorefresh(
    interval=10000,
    key="dashboard_refresh"
)


# ==================================================
# 6. COLLECT SYSTEM METRICS
# ==================================================

metrics = get_system_metrics()
network = check_network()

timestamp = datetime.now()

cpu = metrics["cpu"]
ram = metrics["ram"]
disk = metrics["disk"]

network_status = network["status"]
latency = network["latency"]


# ==================================================
# 7. SAVE MONITORING DATA
# ==================================================

file_exists = (
    os.path.exists(METRICS_FILE)
    and os.path.getsize(METRICS_FILE) > 0
)

with open(METRICS_FILE, "a", newline="") as file:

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
        timestamp,
        cpu,
        ram,
        disk,
        network_status,
        latency
    ])


# ==================================================
# 8. DETECT INFRASTRUCTURE ALERTS
# ==================================================

alerts = []

# CPU thresholds

if cpu >= 85:
    alerts.append({
        "resource": "CPU",
        "severity": "CRITICAL",
        "message": "CPU utilization is critically high",
        "value": cpu
    })

elif cpu >= 70:
    alerts.append({
        "resource": "CPU",
        "severity": "WARNING",
        "message": "CPU utilization is above normal levels",
        "value": cpu
    })


# RAM thresholds

if ram >= 90:
    alerts.append({
        "resource": "RAM",
        "severity": "CRITICAL",
        "message": "Memory utilization is critically high",
        "value": ram
    })

elif ram >= 75:
    alerts.append({
        "resource": "RAM",
        "severity": "WARNING",
        "message": "Memory utilization is high",
        "value": ram
    })


# Disk thresholds

if disk >= 95:
    alerts.append({
        "resource": "Disk",
        "severity": "CRITICAL",
        "message": "Disk utilization is critically high",
        "value": disk
    })

elif disk >= 85:
    alerts.append({
        "resource": "Disk",
        "severity": "WARNING",
        "message": "Disk storage is running low",
        "value": disk
    })


# Network threshold

if network_status != "Connected":
    alerts.append({
        "resource": "Network",
        "severity": "CRITICAL",
        "message": "Network connectivity failure detected",
        "value": "Disconnected"
    })


# ==================================================
# 9. ALERT EVENT HISTORY
# ==================================================

# Keep track of currently active alerts in this session.

if "active_alerts" not in st.session_state:
    st.session_state.active_alerts = set()

previous_alerts = st.session_state.active_alerts

current_alerts = {
    alert["resource"]: alert
    for alert in alerts
}

current_signatures = set(current_alerts.keys())

alert_file_exists = (
    os.path.exists(ALERTS_FILE)
    and os.path.getsize(ALERTS_FILE) > 0
)

with open(ALERTS_FILE, "a", newline="") as file:

    writer = csv.writer(file)

    if not alert_file_exists:
        writer.writerow([
            "Timestamp",
            "Severity",
            "Resource",
            "Message",
            "Value",
            "Event"
        ])

    # Record newly detected alerts.

    for resource in current_signatures - previous_alerts:

        alert = current_alerts[resource]

        writer.writerow([
            timestamp,
            alert["severity"],
            resource,
            alert["message"],
            alert["value"],
            "TRIGGERED"
        ])

    # Record alerts that have been resolved.

    for resource in previous_alerts - current_signatures:

        writer.writerow([
            timestamp,
            "INFO",
            resource,
            f"{resource} returned to normal levels",
            "Normal",
            "RESOLVED"
        ])

st.session_state.active_alerts = current_signatures


# ==================================================
# 10. OVERALL HEALTH STATUS
# ==================================================

if any(a["severity"] == "CRITICAL" for a in alerts):
    health_status = "CRITICAL"

elif any(a["severity"] == "WARNING" for a in alerts):
    health_status = "WARNING"

else:
    health_status = "HEALTHY"


# ==================================================
# 11. DASHBOARD HEADER
# ==================================================

st.title("☁️ Infrastructure Monitoring Dashboard")

st.caption(
    "Real-time system performance, resource utilization "
    "and infrastructure alert monitoring."
)

st.write(
    f"Last Updated: {timestamp.strftime('%d %b %Y | %I:%M:%S %p')}"
)

st.divider()


# ==================================================
# 12. INFRASTRUCTURE OVERVIEW
# ==================================================

st.subheader("Infrastructure Health Overview")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("CPU Utilization", f"{cpu:.1f}%")

with col2:
    st.metric("Memory Utilization", f"{ram:.1f}%")

with col3:
    st.metric("Disk Utilization", f"{disk:.1f}%")


col4, col5 = st.columns(2)

with col4:
    st.metric("Network Status", network_status)

with col5:
    if latency is not None:
        st.metric("Network Latency", f"{latency:.2f} ms")
    else:
        st.metric("Network Latency", "Unavailable")


# ==================================================
# 13. OVERALL SYSTEM HEALTH
# ==================================================

st.divider()

st.subheader("Overall Infrastructure Status")

if health_status == "CRITICAL":
    st.error("🔴 CRITICAL — Immediate investigation required.")

elif health_status == "WARNING":
    st.warning("🟠 WARNING — Some resources need attention.")

else:
    st.success("🟢 HEALTHY — All monitored resources are within thresholds.")


# ==================================================
# 14. RESOURCE GAUGE FUNCTION
# ==================================================

def create_gauge(title, value):

    if value >= 85:
        gauge_color = "#ef4444"

    elif value >= 70:
        gauge_color = "#f59e0b"

    else:
        gauge_color = "#22c55e"

    fig = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=value,
            number={"suffix": "%", "font": {"color": "white"}},
            title={"text": title, "font": {"color": "white"}},
            gauge={
                "axis": {
                    "range": [0, 100],
                    "tickcolor": "white"
                },
                "bar": {"color": gauge_color},
                "bgcolor": "#172235",
                "borderwidth": 1,
                "bordercolor": "#29384f",
                "steps": [
                    {"range": [0, 70], "color": "#1e293b"},
                    {"range": [70, 85], "color": "#713f12"},
                    {"range": [85, 100], "color": "#7f1d1d"}
                ]
            }
        )
    )

    fig.update_layout(
        paper_bgcolor="#0b1120",
        font_color="white",
        height=260,
        margin=dict(l=20, r=20, t=50, b=20)
    )

    return fig


# ==================================================
# 15. RESOURCE GAUGES
# ==================================================

st.divider()

st.subheader("Live Resource Performance")

g1, g2, g3 = st.columns(3)

with g1:
    st.plotly_chart(
        create_gauge("CPU Usage", cpu),
        use_container_width=True
    )

with g2:
    st.plotly_chart(
        create_gauge("RAM Usage", ram),
        use_container_width=True
    )

with g3:
    st.plotly_chart(
        create_gauge("Disk Usage", disk),
        use_container_width=True
    )


# ==================================================
# 16. CURRENT RESOURCE CHART
# ==================================================

st.divider()

st.subheader("Resource Utilization")

resource_data = pd.DataFrame({
    "Resource": ["CPU", "RAM", "Disk"],
    "Usage": [cpu, ram, disk]
})

fig = px.bar(
    resource_data,
    x="Resource",
    y="Usage",
    color="Resource",
    text="Usage",
    range_y=[0, 100],
    title="Current Resource Consumption",
    template="plotly_dark"
)

fig.update_traces(
    texttemplate="%{text:.1f}%",
    textposition="outside"
)

fig.update_layout(
    paper_bgcolor="#0b1120",
    plot_bgcolor="#0b1120",
    font_color="white",
    showlegend=False,
    yaxis_title="Usage (%)"
)

st.plotly_chart(fig, use_container_width=True)


# ==================================================
# 17. HISTORICAL DATA FILTER
# ==================================================

st.divider()

st.subheader("Historical System Monitoring")

time_filter = st.selectbox(
    "Select monitoring period",
    [
        "Last 1 hour",
        "Last 6 hours",
        "Last 24 hours",
        "Last 7 days",
        "All records"
    ]
)

if os.path.exists(METRICS_FILE):

    history = pd.read_csv(METRICS_FILE)

    if not history.empty:

        history["Timestamp"] = pd.to_datetime(
            history["Timestamp"]
        )

        now = pd.Timestamp.now()

        if time_filter == "Last 1 hour":
            filtered_history = history[
                history["Timestamp"] >= now - pd.Timedelta(hours=1)
            ]

        elif time_filter == "Last 6 hours":
            filtered_history = history[
                history["Timestamp"] >= now - pd.Timedelta(hours=6)
            ]

        elif time_filter == "Last 24 hours":
            filtered_history = history[
                history["Timestamp"] >= now - pd.Timedelta(hours=24)
            ]

        elif time_filter == "Last 7 days":
            filtered_history = history[
                history["Timestamp"] >= now - pd.Timedelta(days=7)
            ]

        else:
            filtered_history = history

        if not filtered_history.empty:

            history_chart = px.line(
                filtered_history,
                x="Timestamp",
                y=["CPU", "RAM", "Disk"],
                markers=True,
                title="Historical Resource Utilization",
                template="plotly_dark"
            )

            history_chart.update_layout(
                paper_bgcolor="#0b1120",
                plot_bgcolor="#0b1120",
                font_color="white",
                yaxis_title="Usage (%)",
                xaxis_title="Time"
            )

            st.plotly_chart(
                history_chart,
                use_container_width=True
            )

        else:
            st.info("No records available for this period.")

    else:
        st.info("Monitoring history is empty.")

else:
    st.info("No monitoring history available.")


# ==================================================
# 18. INFRASTRUCTURE ALERT CENTER
# ==================================================

st.divider()

st.subheader("🚨 Infrastructure Alert Center")

if alerts:

    for alert in alerts:

        message = (
            f"{alert['message']} | "
            f"Value: {alert['value']}"
        )

        if alert["severity"] == "CRITICAL":
            st.error(f"🔴 CRITICAL: {message}")

        else:
            st.warning(f"🟠 WARNING: {message}")

else:
    st.success("No active infrastructure alerts detected.")


# ==================================================
# 19. ALERT HISTORY
# ==================================================

st.divider()

st.subheader("Alert Event History")

if os.path.exists(ALERTS_FILE):

    alert_history = pd.read_csv(ALERTS_FILE)

    if not alert_history.empty:

        alert_filter = st.selectbox(
            "Filter alert events",
            [
                "All Events",
                "Triggered",
                "Resolved",
                "Critical",
                "Warning"
            ]
        )

        if alert_filter == "Triggered":
            displayed_alerts = alert_history[
                alert_history["Event"] == "TRIGGERED"
            ]

        elif alert_filter == "Resolved":
            displayed_alerts = alert_history[
                alert_history["Event"] == "RESOLVED"
            ]

        elif alert_filter == "Critical":
            displayed_alerts = alert_history[
                alert_history["Severity"] == "CRITICAL"
            ]

        elif alert_filter == "Warning":
            displayed_alerts = alert_history[
                alert_history["Severity"] == "WARNING"
            ]

        else:
            displayed_alerts = alert_history

        st.dataframe(
            displayed_alerts.tail(50).iloc[::-1],
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info("No alert events recorded yet.")

else:
    st.info("Alert history will appear when an alert is detected.")


# ==================================================
# 20. RECENT MONITORING RECORDS
# ==================================================

st.divider()

st.subheader("Recent Monitoring Records")

if os.path.exists(METRICS_FILE):

    recent_history = pd.read_csv(METRICS_FILE)

    if not recent_history.empty:

        st.dataframe(
            recent_history.tail(10).iloc[::-1],
            use_container_width=True,
            hide_index=True
        )


# ==================================================
# 21. MANUAL REFRESH
# ==================================================

st.divider()

if st.button("🔄 Refresh Monitoring Data"):
    st.rerun()

st.caption(
    "Dashboard automatically refreshes every 10 seconds."
)


# ==================================================
# 22. FOOTER
# ==================================================

st.divider()

st.caption(
    "InfraMonitor v2.0 | Python | Streamlit | Plotly | Psutil"
)

st.caption(
    "Current implementation monitors the local Windows system. "
    "Cloud VM integration is a planned future enhancement."
)
