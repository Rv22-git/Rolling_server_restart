import requests
import random
import time
from config.settings import SERVERS
from utils.helpers import get_server_url

def simulate_traffic():
    while True:
        server = random.choice(SERVERS)
        url = get_server_url(server['id'], '/metrics')
        if url:
            try:
                requests.get(url)
            except:
                pass
        time.sleep(random.uniform(0.1, 1.0))

if __name__ == '__main__':
    simulate_traffic()