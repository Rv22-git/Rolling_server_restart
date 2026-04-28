from tools.metrics_tool import get_metrics
from tools.load_balancer_tool import get_active_servers
from config.settings import SERVERS
from utils.logger import logger

def select_server(anomalies):
    if not anomalies:
        return None
    # Select server with highest memory usage
    max_memory = 0
    selected = None
    for server_id in anomalies:
        metrics = get_metrics(server_id)
        if metrics and metrics['memory_usage'] > max_memory:
            max_memory = metrics['memory_usage']
            selected = server_id
    logger.info(f"Selected server {selected} for restart")
    return selected