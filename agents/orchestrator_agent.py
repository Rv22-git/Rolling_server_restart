from agents.trigger_agent import detect_anomaly
from agents.validation_agent import validate_restart
from agents.selection_agent import select_server
from agents.recovery_agent import handle_restart
from memory.vector_store import VectorStore
from utils.logger import logger
import time

def orchestrate_restart():
    store = VectorStore()
    while True:
        anomalies = detect_anomaly()
        if anomalies:
            server_to_restart = select_server(anomalies)
            if server_to_restart and validate_restart(server_to_restart):
                success = handle_restart(server_to_restart)
                outcome = {'server': server_to_restart, 'success': success, 'timestamp': time.time()}
                store.add_entry(outcome)
                logger.info(f"Restart outcome: {outcome}")
        time.sleep(15)  # Check every 15 seconds for local demos
