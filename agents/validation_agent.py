from tools.health_tool import get_health
from config.settings import SERVERS
from utils.logger import logger

def validate_restart(server_id):
    health = get_health(server_id)
    if health:
        if health.get('status') == 'healthy':
            logger.info(f"Server {server_id} is safe to restart")
            return True
        logger.warning(f"Server {server_id} is unhealthy, restart is required")
        return True
    logger.warning(f"Server {server_id} health could not be determined")
    return False
