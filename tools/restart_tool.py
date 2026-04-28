import requests
from utils.helpers import get_server_url

def restart_server(server_id):
    url = get_server_url(server_id, '/restart')
    if url:
        response = requests.post(url)
        return response.json()
    return None