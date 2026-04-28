from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
import json
import threading
import time
import requests
from config.settings import SERVERS
from memory.vector_store import VectorStore
from simulation.server_manager import start_servers, stop_servers, processes
from simulation.traffic_simulator import simulate_traffic
from simulation.anomaly_injector import inject_anomalies
from workflows.aiops_loop import run_aiops_loop
from tools.load_balancer_tool import get_active_servers
from utils.helpers import get_server_url
from utils.logger import logger

app = FastAPI()

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# State management
state = {
    'servers_started': False,
    'aiops_started': False,
    'traffic_started': False,
    'anomaly_started': False,
    'aiops_thread': None,
    'traffic_thread': None,
    'anomaly_thread': None,
    'logs': []
}

store = VectorStore()

# Serve HTML
@app.get("/")
async def serve_html():
    return FileResponse("dashboards/index.html")

# API endpoints
@app.get("/api/status")
def get_status():
    server_status = []
    for server in SERVERS:
        health = None
        metrics = None
        url = get_server_url(server['id'], '/health')
        try:
            response = requests.get(url, timeout=1)
            if response.ok:
                health = response.json()
        except:
            health = {'status': 'offline'}
        
        url = get_server_url(server['id'], '/metrics')
        try:
            response = requests.get(url, timeout=1)
            if response.ok:
                metrics = response.json()
        except:
            metrics = None
        
        server_status.append({
            'id': server['id'],
            'port': server['port'],
            'health': health,
            'metrics': metrics,
            'active_in_lb': server['id'] in get_active_servers()
        })
    
    active = [s for s in server_status if s['active_in_lb']]
    unhealthy = [s for s in server_status if s['health'] and s['health'].get('status') != 'healthy']
    
    # Read logs
    logs = []
    try:
        with open('logs/aiops.log', 'r', encoding='utf-8') as f:
            logs = f.readlines()[-50:]
    except:
        logs = []
    
    return {
        'servers_started': state['servers_started'],
        'aiops_running': state['aiops_started'],
        'active_servers': [{'id': s['id'], 'port': s['port']} for s in active],
        'active_servers_count': len(active),
        'unhealthy_servers': [{'id': s['id'], 'port': s['port'], 'health': s['health']} for s in unhealthy],
        'unhealthy_servers_count': len(unhealthy),
        'history': store.get_all(),
        'logs': [''.join(logs)]
    }

@app.get("/api/servers/list")
def list_servers():
    return {'servers': [{'id': s['id'], 'port': s['port']} for s in SERVERS]}

@app.get("/api/servers/{server_id}/metrics")
def get_server_metrics(server_id: str):
    server = next((s for s in SERVERS if s['id'] == server_id), None)
    if not server:
        return {'error': 'Server not found'}, 404
    
    health = None
    metrics = None
    url = get_server_url(server_id, '/health')
    try:
        response = requests.get(url, timeout=1)
        if response.ok:
            health = response.json()
    except:
        health = {'status': 'offline'}
    
    url = get_server_url(server_id, '/metrics')
    try:
        response = requests.get(url, timeout=1)
        if response.ok:
            metrics = response.json()
    except:
        metrics = {}
    
    return {
        'id': server_id,
        'port': server['port'],
        'health': health,
        'metrics': metrics,
        'active_in_lb': server_id in get_active_servers()
    }

@app.post("/api/servers/start")
def start_fake_servers():
    if state['servers_started']:
        return {'status': 'error', 'message': 'Servers already running'}
    
    try:
        start_servers()
        state['servers_started'] = True
        time.sleep(2)
        logger.info("Servers started via API")
        return {'status': 'success', 'message': 'Servers started'}
    except Exception as e:
        return {'status': 'error', 'message': str(e)}

@app.post("/api/servers/stop")
def stop_fake_servers():
    if not state['servers_started']:
        return {'status': 'error', 'message': 'Servers not running'}
    
    try:
        stop_servers()
        state['servers_started'] = False
        state['aiops_started'] = False
        logger.info("Servers stopped via API")
        return {'status': 'success', 'message': 'Servers stopped'}
    except Exception as e:
        return {'status': 'error', 'message': str(e)}

@app.post("/api/aiops/start")
def start_aiops_system():
    if not state['servers_started']:
        return {'status': 'error', 'message': 'Start servers first'}
    
    if state['aiops_started']:
        return {'status': 'error', 'message': 'AIOps already running'}
    
    try:
        state['aiops_thread'] = run_aiops_loop()
        state['aiops_started'] = True
        
        state['traffic_thread'] = threading.Thread(target=simulate_traffic, daemon=True)
        state['traffic_thread'].start()
        state['traffic_started'] = True
        
        state['anomaly_thread'] = threading.Thread(target=inject_anomalies, daemon=True)
        state['anomaly_thread'].start()
        state['anomaly_started'] = True
        
        logger.info("AIOps system started via API")
        return {'status': 'success', 'message': 'AIOps system started'}
    except Exception as e:
        return {'status': 'error', 'message': str(e)}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
