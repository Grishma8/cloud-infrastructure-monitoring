import socket
import time


def check_network():

    host = "google.com"
    port = 443

    try:
        start_time = time.time()

        connection = socket.create_connection(
            (host, port), timeout=5
        )

        end_time = time.time()

        connection.close()

        latency = (end_time - start_time) * 1000

        return {
            "status": "Connected",
            "latency": round(latency, 2)
        }

    except OSError:

        return {
            "status": "Disconnected",
            "latency": None
        }


if __name__ == "__main__":

    result = check_network()

    print("NETWORK MONITORING")
    print("------------------")
    print("Status:", result["status"])
    print("Latency:", result["latency"], "ms")