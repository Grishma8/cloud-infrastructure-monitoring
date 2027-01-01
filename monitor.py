import psutil
from datetime import datetime


def get_system_metrics():

    # CPU Usage
    cpu_usage = psutil.cpu_percent(interval=1)

    # RAM Usage
    memory = psutil.virtual_memory()
    ram_usage = memory.percent

    # Disk Usage
    disk = psutil.disk_usage('/')
    disk_usage = disk.percent

    # Current Time
    current_time = datetime.now()

    # Store all metrics
    system_data = {
        "cpu": cpu_usage,
        "ram": ram_usage,
        "disk": disk_usage,
        "timestamp": current_time
    }

    return system_data


if __name__ == "__main__":

    metrics = get_system_metrics()

    print("CLOUD INFRASTRUCTURE MONITORING")
    print("--------------------------------")

    print(f"CPU Usage: {metrics['cpu']}%")
    print(f"RAM Usage: {metrics['ram']}%")
    print(f"Disk Usage: {metrics['disk']}%")
    print(f"Time: {metrics['timestamp']}")