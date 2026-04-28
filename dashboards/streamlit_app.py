import threading
import requests
import streamlit as st
from config.settings import SERVERS
from memory.vector_store import VectorStore
from simulation.server_manager import start_servers, stop_servers
from simulation.traffic_simulator import simulate_traffic
from simulation.anomaly_injector import inject_anomalies
from workflows.aiops_loop import run_aiops_loop
from tools.load_balancer_tool import get_active_servers
from utils.helpers import get_server_url

st.set_page_config(page_title="AIOps Rolling Restart UI", layout="wide")

if 'servers_started' not in st.session_state:
    st.session_state.servers_started = False
if 'aiops_started' not in st.session_state:
    st.session_state.aiops_started = False
if 'traffic_started' not in st.session_state:
    st.session_state.traffic_started = False
if 'anomaly_started' not in st.session_state:
    st.session_state.anomaly_started = False
if 'aiops_thread' not in st.session_state:
    st.session_state.aiops_thread = None
if 'traffic_thread' not in st.session_state:
    st.session_state.traffic_thread = None
if 'anomaly_thread' not in st.session_state:
    st.session_state.anomaly_thread = None

store = VectorStore()

st.title("AIOps Rolling Restart Dashboard")
st.write("Use this UI to start servers, launch the AIOps workflow, and monitor real-time health, load balancer status, and agent activity.")

col1, col2, col3 = st.columns(3)
with col1:
    if st.button("Start Fake Servers"):
        if not st.session_state.servers_started:
            start_servers()
            st.session_state.servers_started = True
            st.success("Fake servers started.")
        else:
            st.info("Fake servers already running.")
with col2:
    if st.button("Start AIOps System"):
        if not st.session_state.servers_started:
            st.warning("Start fake servers before launching AIOps.")
        elif not st.session_state.aiops_started:
            st.session_state.aiops_thread = run_aiops_loop()
            st.session_state.aiops_started = True
            st.session_state.traffic_thread = threading.Thread(target=simulate_traffic, daemon=True)
            st.session_state.traffic_thread.start()
            st.session_state.traffic_started = True
            st.session_state.anomaly_thread = threading.Thread(target=inject_anomalies, daemon=True)
            st.session_state.anomaly_thread.start()
            st.session_state.anomaly_started = True
            st.success("AIOps system started.")
        else:
            st.info("AIOps system already running.")
with col3:
    if st.button("Stop Fake Servers"):
        if st.session_state.servers_started:
            stop_servers()
            st.session_state.servers_started = False
            st.success("Fake servers stopped.")
        else:
            st.info("Fake servers are not running.")

status_col1, status_col2, status_col3 = st.columns(3)
with status_col1:
    st.metric("Servers Started", "Yes" if st.session_state.servers_started else "No")
with status_col2:
    st.metric("AIOps Running", "Yes" if st.session_state.aiops_started else "No")
with status_col3:
    st.metric("Traffic Injected", "Yes" if st.session_state.traffic_started else "No")

st.markdown("---")

@st.cache_data(ttl=5)
def get_server_status(server):
    health = None
    metrics = None
    url = get_server_url(server['id'], '/health')
    try:
        response = requests.get(url, timeout=1)
        if response.ok:
            health = response.json()
    except requests.RequestException:
        health = {'status': 'offline'}

    url = get_server_url(server['id'], '/metrics')
    try:
        response = requests.get(url, timeout=1)
        if response.ok:
            metrics = response.json()
    except requests.RequestException:
        metrics = None

    return {
        'id': server['id'],
        'port': server['port'],
        'health': health,
        'metrics': metrics,
        'active_in_lb': server['id'] in get_active_servers()
    }

status_rows = [get_server_status(server) for server in SERVERS]
active_servers = [row for row in status_rows if row['active_in_lb']]
failed_servers = [row for row in status_rows if row['health'] and row['health'].get('status') == 'unhealthy']

top_col1, top_col2 = st.columns(2)
with top_col1:
    st.subheader("Load Balancer Status")
    st.write(f"Active servers: {len(active_servers)} / {len(SERVERS)}")
    st.write([server['id'] for server in active_servers])
with top_col2:
    st.subheader("Failure / Unhealthy Servers")
    if failed_servers:
        st.write([{ 'id': row['id'], 'port': row['port'], 'health': row['health'] } for row in failed_servers])
    else:
        st.write("No unhealthy servers detected.")

st.markdown("---")
metrics_col, history_col = st.columns((2, 1))
with metrics_col:
    st.subheader("Live Server Metrics")
    selected = st.selectbox("Select server", [server['id'] for server in SERVERS])
    selected_status = next((row for row in status_rows if row['id'] == selected), None)
    if selected_status:
        st.write("**Health**")
        st.json(selected_status['health'] or {"status": "offline"})
        st.write("**Metrics**")
        st.json(selected_status['metrics'] or {"message": "metrics unavailable"})
        st.write("**Load Balancer**")
        st.write("Active" if selected_status['active_in_lb'] else "Removed")

with history_col:
    st.subheader("Restart History")
    history = store.get_all()
    if history:
        for entry in history[-20:][::-1]:
            st.write(entry)
    else:
        st.write("No restart history yet.")

st.markdown("---")
st.subheader("Agent and Log History")
try:
    with open('logs/aiops.log', 'r', encoding='utf-8') as f:
        lines = f.readlines()[-40:]
    st.text(''.join(lines))
except FileNotFoundError:
    st.write("No log file found yet.")

st.markdown("---")
st.subheader("Demo Instructions")
st.write(
    "1. Press **Start Fake Servers** first.\n"
    "2. Then press **Start AIOps System** to launch traffic, anomaly injection, and the restart workflow.\n"
    "3. The dashboard updates on refresh and shows active servers, unhealthy servers, and action history.\n"
    "4. If a failure happens, the affected server should leave the active load balancer list and return after restart."
)
