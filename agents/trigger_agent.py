from tools.metrics_tool import get_metrics
from tools.health_tool import get_health
from config.settings import THRESHOLDS, SERVERS
from utils.logger import logger

def detect_anomaly():
    anomalies = []
    for server in SERVERS:
        metrics = get_metrics(server['id'])
        health = get_health(server['id'])
        if health and health.get('status') != 'healthy':
            anomalies.append(server['id'])
            logger.info(f"Anomaly detected on {server['id']} due to health: {health}")
            continue
        if metrics:
            if metrics['memory_usage'] > THRESHOLDS['memory_threshold'] or \
               metrics['cpu_usage'] > THRESHOLDS['cpu_threshold'] or \
               metrics['error_rate'] > THRESHOLDS['error_rate_threshold']:
                anomalies.append(server['id'])
                logger.info(f"Anomaly detected on {server['id']}: {metrics}")
    return anomalies