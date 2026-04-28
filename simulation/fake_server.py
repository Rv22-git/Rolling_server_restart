from flask import Flask, jsonify, request
import random
import os

app = Flask(__name__)

# Dummy metrics
metrics = {
    'memory_usage': 50,
    'cpu_usage': 30,
    'error_rate': 0.01
}

anomalies = {
    'memory_leak': False,
    'failure': False
}

@app.route('/health', methods=['GET'])
def health():
    if anomalies['failure']:
        return jsonify({'status': 'unhealthy'}), 500
    return jsonify({'status': 'healthy'})

@app.route('/metrics', methods=['GET'])
def get_metrics():
    # Simulate changing metrics
    metrics['memory_usage'] = min(100, metrics['memory_usage'] + random.randint(-5, 5))
    metrics['cpu_usage'] = min(100, metrics['cpu_usage'] + random.randint(-10, 10))
    metrics['error_rate'] = min(1.0, max(0.0, metrics['error_rate'] + random.uniform(-0.01, 0.01)))
    if anomalies['memory_leak']:
        metrics['memory_usage'] = min(100, metrics['memory_usage'] + 10)
        metrics['error_rate'] = min(1.0, metrics['error_rate'] + 0.05)
    if anomalies['failure']:
        metrics['cpu_usage'] = min(100, metrics['cpu_usage'] + 15)
        metrics['error_rate'] = min(1.0, metrics['error_rate'] + 0.2)
    return jsonify(metrics)

@app.route('/restart', methods=['POST'])
def restart():
    # Simulate restart
    global anomalies
    anomalies = {'memory_leak': False, 'failure': False}
    metrics['memory_usage'] = 50
    metrics['cpu_usage'] = 30
    metrics['error_rate'] = 0.01
    return jsonify({'status': 'restarted'})

@app.route('/inject', methods=['POST'])
def inject_anomaly():
    data = request.get_json(silent=True) or {}
    anomaly_type = data.get('type')
    if anomaly_type not in anomalies:
        return jsonify({'status': 'error', 'message': 'unknown anomaly type'}), 400

    anomalies[anomaly_type] = True
    return jsonify({'status': 'injected', 'type': anomaly_type})

if __name__ == '__main__':
    port = int(os.getenv('PORT', 5001))
    app.run(port=port, debug=False)