import requests
import random
import time
from config.settings import SERVERS
from utils.helpers import get_server_url

def inject_anomalies():
    while True:
        time.sleep(random.randint(5, 20))  # Inject every 10-30 seconds for local demos
        server = random.choice(SERVERS)
        anomaly_type = random.choice(['memory_leak', 'failure'])
        url = get_server_url(server['id'], '/inject')
        try:
            response = requests.post(url, json={'type': anomaly_type}, timeout=5)
            if response.ok:
                print(f"Injected {anomaly_type} on {server['id']}")
            else:
                print(f"Failed to inject {anomaly_type} on {server['id']} - {response.status_code}")
        except Exception as exc:
            print(f"Injection error for {server['id']}: {exc}")

if __name__ == '__main__':
    inject_anomalies()