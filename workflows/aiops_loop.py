from agents.orchestrator_agent import orchestrate_restart
import threading

def run_aiops_loop():
    thread = threading.Thread(target=orchestrate_restart)
    thread.daemon = True
    thread.start()
    return thread