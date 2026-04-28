import yaml

# Load server configurations
with open('config/servers.yaml', 'r') as f:
    SERVERS = yaml.safe_load(f)['servers']

# Load thresholds
with open('config/thresholds.yaml', 'r') as f:
    THRESHOLDS = yaml.safe_load(f)

NUM_SERVERS = len(SERVERS)
LOG_FILE = 'logs/aiops.log'
HISTORY_FILE = 'memory/history.json'