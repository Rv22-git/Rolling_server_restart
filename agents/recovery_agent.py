from tools.restart_tool import restart_server
from tools.load_balancer_tool import remove_from_lb, add_to_lb
from tools.health_tool import get_health
from utils.logger import logger

def handle_restart(server_id):
    try:
        # Remove from LB
        remove_from_lb(server_id)
        logger.info(f"Removed {server_id} from load balancer")

        # Restart
        result = restart_server(server_id)
        if result and result.get('status') == 'restarted':
            logger.info(f"Restarted {server_id}")
        else:
            logger.error(f"Failed to restart {server_id}")
            return False

        # Add back to LB
        add_to_lb(server_id)
        logger.info(f"Added {server_id} back to load balancer")
        return True
    except Exception as e:
        logger.error(f"Error during restart of {server_id}: {e}")
        return False