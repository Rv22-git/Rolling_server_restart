from config.settings import SERVERS

# Simulate load balancer
active_servers = [server['id'] for server in SERVERS]

def add_to_lb(server_id):
    if server_id not in active_servers:
        active_servers.append(server_id)

def remove_from_lb(server_id):
    if server_id in active_servers:
        active_servers.remove(server_id)

def get_active_servers():
    return active_servers.copy()