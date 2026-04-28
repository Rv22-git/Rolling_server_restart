# AIOps Rolling Server Restart Simulation

## 🚀 Overview

This project simulates an AIOps-based Rolling Server Restart system using AI agents and dummy data. It mimics a real production environment where intelligent agents monitor system health, detect anomalies, and perform controlled server restarts with minimal or zero downtime.

Since enterprise tools like Kubernetes, Prometheus, and Splunk cannot be easily replicated locally, this project uses lightweight simulations to recreate their behavior.

## 🧠 Production vs. Local Simulation Mapping

| Production Tool          | Purpose                  | Local Simulation |
|--------------------------|--------------------------|------------------|
| GitHub Actions          | Trigger workflows       | Used as-is      |
| Splunk                  | Logs & errors           | JSON/log files  |
| Kubernetes              | Server management       | Flask-based fake servers |
| Prometheus / InfluxDB   | Metrics                 | `/metrics` API simulation |
| NGINX                   | Load balancing          | Python list (active servers) |
| PostgreSQL              | Infra dependencies      | SQLite          |

## 📂 Project Structure

### 🤖 agents/ (AI Decision Layer)
Implements AIOps agents responsible for decision-making.

- `trigger_agent.py`: Detects anomalies using metrics/logs (uses simulated data)
- `validation_agent.py`: Checks if system is safe to restart (uses SQLite + health APIs)
- `selection_agent.py`: Chooses which server to restart (uses metrics + load data)
- `recovery_agent.py`: Handles failure scenarios (uses logs + health signals)
- `orchestrator_agent.py`: Controls the entire workflow
- `__init__.py`: Package initializer

**Tools Used**: Local dummy JSON/APIs; Real-world equivalent: Prometheus, Splunk

### ⚙️ tools/ (Execution Layer)
Performs actual actions (deterministic, no AI).

- `metrics_tool.py`: Fetches server metrics from `/metrics` endpoint
- `health_tool.py`: Calls `/health` endpoint to check server status
- `restart_tool.py`: Triggers `/restart` API to restart a server
- `load_balancer_tool.py`: Simulates adding/removing servers from load balancer
- `__init__.py`: Package initializer

**Tools Used**: Local Flask APIs + Python; Real-world: Kubernetes, NGINX

### 🧪 simulation/ (Core Simulation)
Simulates real infrastructure for testing.

- `fake_server.py`: Flask server with endpoints: `/health`, `/metrics`, `/restart`
- `server_manager.py`: Starts 20 servers on different ports
- `traffic_simulator.py`: Generates random load/requests
- `anomaly_injector.py`: Simulates memory leaks and failures
- `__init__.py`: Package initializer

**Tools Used**: Local Flask; Real-world: Kubernetes, EC2

### ⚙️ config/
Stores system configuration.

- `servers.yaml`: Definitions for 20 servers (ports, IDs)
- `thresholds.yaml`: Memory, CPU, and error rate thresholds
- `settings.py`: Global configuration settings

**Tools Used**: Local YAML/Python; Real-world: Config services

### 🔄 workflows/
Defines execution flows.

- `rolling_restart.py`: Core restart logic
- `aiops_loop.py`: Continuous monitoring loop
- `__init__.py`: Package initializer

**Tools Used**: Local Python loops; Real-world: Airflow/CI pipelines

### 🧠 memory/
Stores historical data for AI learning.

- `history.json`: Past restart outcomes
- `vector_store.py`: (Optional) Similarity-based learning store
- `__init__.py`: Package initializer

**Tools Used**: Local JSON/simple store; Real-world: Vector DB/analytics

### 🌐 api/ (Optional)
Exposes APIs for external control.

- `app.py`: FastAPI/Flask app
- `routes.py`: API route definitions

### 🛠️ utils/
Reusable helper utilities.

- `logger.py`: Logging utilities
- `helpers.py`: Common functions
- `constants.py`: Constant definitions

### ✅ tests/
Testing suite.

- `test_agents.py`: Tests for AI agents
- `test_tools.py`: Tests for tools
- `test_workflow.py`: Tests for workflows

### 📜 logs/
Generated logs (simulating Splunk).

- `aiops.log`: Main log file

### 📊 dashboards/ (Optional)
Visualization components.

- `streamlit_app.py`: Streamlit dashboard
- `metrics.json`: Metrics data for visualization

### 🔁 .github/workflows/
Automation via GitHub Actions.

- `aiops.yml`: Workflow to run simulation and AIOps loop

### 🚀 main.py
Entry point of the system. Starts simulation and AIOps workflow.

## ⚙️ How the System Works

1. **Servers Generate Data**: Each fake server produces metrics (memory, CPU) and logs.
2. **Trigger Agent**: Detects anomalies based on metrics/logs.
3. **Validation Agent**: Ensures the system is safe for restart.
4. **Selection Agent**: Picks the server to restart based on metrics and load.
5. **Restart Process**:
   - Remove from load balancer
   - Restart server
   - Add back to load balancer
6. **Recovery Agent**: Handles any failures during restart.
7. **Orchestrator Agent**: Manages the overall flow.

## ▶️ Installation and Usage

### Prerequisites
- Python 3.8+
- pip

### Step 1: Clone the Repository
```bash
git clone <your-repo-url>
cd aiops-rolling-restart
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Start the Simulation (20 Servers)
```bash
python simulation/server_manager.py
```

### Step 4: Run the AIOps System
```bash
python main.py
```

### Step 4b: Run the Web Dashboard UI (HTML/CSS/JavaScript)
```bash
python -m uvicorn api.app:app --host 0.0.0.0 --port 8000
```

Then open your browser and visit: `http://localhost:8000`

The dashboard provides a modern web UI to:
- Start/stop fake servers
- Launch the AIOps workflow
- Monitor active servers in real-time
- View unhealthy/failed servers
- See live metrics for any server
- Track restart history
- View agent action logs

### What normal execution looks like
- `simulation/server_manager.py` starts all fake servers on configured ports.
- `main.py` starts traffic generation, anomaly injection, and the AIOps loop.
- The console prints status messages from `anomaly_injector.py`, and `utils/logger.py` writes both to `logs/aiops.log` and the console.
- Every 15 seconds, the orchestrator checks server health and metrics.
- If no anomalies appear, the system continues running with no restart activity.

### What happens when an anomaly occurs
- The anomaly injector randomly marks a server with `memory_leak` or `failure`.
- The trigger agent detects the issue via `/metrics` or `/health`.
- The selection agent chooses the most affected server for restart.
- The validation agent confirms the server is ready for restart.
- The restart agent removes it from the load balancer, calls `/restart`, and then adds it back.
- Console/log output will show messages like:
  - `Injected memory_leak on server-03`
  - `Anomaly detected on server-03: {...}`
  - `Selected server server-03 for restart`
  - `Removed server-03 from load balancer`
  - `Restarted server-03`
  - `Added server-03 back to load balancer`

### Expected local demo behavior
- Normal mode: repeated health/metrics polling with no restarts.
- Anomaly mode: once a simulated failure is injected, the restart workflow runs within 15 seconds.
- After restart, the server metrics and health return to stable values.

### Step 5: (Optional) Run via GitHub Actions
1. Push code to GitHub
2. Go to the Actions tab
3. Click "Run Workflow"

## 🎯 Key Features Demonstrated

- AIOps-based automation with AI agents
- Multi-agent decision-making system
- Rolling restart strategy for zero-downtime
- Simulation of enterprise tools locally
- Continuous monitoring and anomaly detection
- Historical learning from past restarts

## 🤝 Contributing

Contributions are welcome! Please open an issue or submit a pull request.

## 📄 License

This project is licensed under the MIT License.