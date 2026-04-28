import requests
from utils.helpers import get_server_url

def get_metrics(server_id):
    url = get_server_url(server_id, '/metrics')
    if url:
        response = requests.get(url)
        return response.json()
    return None