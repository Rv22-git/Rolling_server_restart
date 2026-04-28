from simulation.server_manager import start_servers
from simulation.traffic_simulator import simulate_traffic
from simulation.anomaly_injector import inject_anomalies
from workflows.aiops_loop import run_aiops_loop
import threading
import time

if __name__ == '__main__':
    print("Starting simulation...")
    start_servers()
    time.sleep(2)  # Wait for servers to start

    # Start traffic simulator
    traffic_thread = threading.Thread(target=simulate_traffic)
    traffic_thread.daemon = True
    traffic_thread.start()

    # Start anomaly injector
    anomaly_thread = threading.Thread(target=inject_anomalies)
    anomaly_thread.daemon = True
    anomaly_thread.start()

    # Start AIOps loop
    aiops_thread = run_aiops_loop()

    print("System running. Press Ctrl+C to stop.")
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("Stopping...")