## 📸 Dashboard Preview

![Cloud Infrastructure Monitoring Dashboard](screenshots/dashboard.png)

# ☁️ Cloud Infrastructure Monitoring Dashboard

A Python-based infrastructure monitoring dashboard built with Streamlit to monitor system health, resource utilization, and network connectivity in real time.

## 📌 Project Overview

This project monitors a local Windows system and provides a visual overview of its infrastructure health through an interactive dashboard.

It collects system metrics, checks network connectivity, records historical data, and generates alerts when resource usage exceeds configured thresholds.

## ✨ Features

- **CPU Monitoring:** Tracks processor utilization.
- **Memory Monitoring:** Displays RAM usage.
- **Disk Monitoring:** Tracks disk utilization.
- **Network Monitoring:** Checks connectivity and connection latency.
- **Interactive Dashboard:** Displays real-time metrics using Streamlit.
- **Gauge Visualizations:** Shows CPU, RAM, and disk utilization.
- **Historical Monitoring:** Stores system metrics in CSV files.
- **Threshold-Based Alerts:** Identifies warning and critical conditions.
- **Alert History:** Records triggered and resolved alerts.
- **Auto Refresh:** Updates dashboard data every 10 seconds.
- **Historical Filters:** View monitoring records across different time periods.

## 🛠️ Technologies Used

- Python
- Streamlit
- Psutil
- Pandas
- Plotly
- Socket Programming
- CSV

## 🏗️ Project Structure

```text
cloud-infrastructure-monitoring/
│
├── app.py                  # Streamlit dashboard
├── monitor.py              # System resource monitoring
├── network.py              # Network connectivity checks
├── requirements.txt        # Python dependencies
├── README.md               # Project documentation
├── .gitignore              # Ignored files
│
└── logs/                   # Local monitoring and alert history
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Grishma8/cloud-infrastructure-monitoring.git
```

### 2. Navigate to the project directory

```bash
cd cloud-infrastructure-monitoring
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment (Windows)

```powershell
venv\Scripts\Activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the dashboard

```bash
streamlit run app.py
```

The dashboard will open in your browser, usually at:

`http://localhost:8501`

## 🚨 Alert Thresholds

| Resource | Warning | Critical |
|---|---:|---:|
| CPU | 70% | 85% |
| RAM | 75% | 90% |
| Disk | 85% | 95% |
| Network | — | Disconnected |

## 📊 Monitoring Scope

The current version monitors the local Windows machine. It does not yet collect metrics from Google Cloud or other remote cloud infrastructure.

## 🚀 Future Enhancements

- Integrate Google Cloud Compute Engine VM monitoring.
- Add cloud-based infrastructure metrics.
- Implement automated email notifications.
- Add Docker container monitoring.
- Explore deployment on a cloud platform.

## 👩‍💻 Author

**Grishma Barbate**

GitHub: [@Grishma8](https://github.com/Grishma8)

---

*Built as a hands-on project to strengthen Python, infrastructure monitoring, and cloud/DevOps engineering skills.*