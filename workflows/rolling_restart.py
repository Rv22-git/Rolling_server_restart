from agents.recovery_agent import handle_restart
from agents.validation_agent import validate_restart
from agents.selection_agent import select_server
from agents.trigger_agent import detect_anomaly

def rolling_restart():
    anomalies = detect_anomaly()
    if anomalies:
        server = select_server(anomalies)
        if server and validate_restart(server):
            return handle_restart(server)
    return False