import os
import subprocess
import sys
import time
from config.settings import SERVERS

processes = []

def start_servers():
    for server in SERVERS:
        port = server['port']
        env = os.environ.copy()
        env['PORT'] = str(port)
        # Start each fake_server on a different port using the current Python interpreter.
        proc = subprocess.Popen([sys.executable, '-m', 'simulation.fake_server'], env=env)
        processes.append(proc)
        time.sleep(0.1)  # Small delay

def stop_servers():
    for proc in processes:
        proc.terminate()
        proc.wait()

if __name__ == '__main__':
    start_servers()
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        stop_servers()