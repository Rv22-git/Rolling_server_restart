import requests
import time
from config.settings import SERVERS

def make_request(url, method='GET', data=None):
    try:
        if method == 'POST':
            response = requests.post(url, json=data)
        else:
            response = requests.get(url)
        return response.json()
    except Exception as e:
        return {'error': str(e)}

def get_server_url(server_id, endpoint):
    for server in SERVERS:
        if server['id'] == server_id:
            return f"http://localhost:{server['port']}{endpoint}"
    return None