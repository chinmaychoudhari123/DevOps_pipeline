from flask import Flask, jsonify
from prometheus_flask_exporter import PrometheusMetrics
import socket, os

app = Flask(__name__)
metrics = PrometheusMetrics(app)   # auto-exposes /metrics for Prometheus

@app.route("/")
def home():
    return jsonify(message="Hello from the DevOps demo app!", hostname=socket.gethostname())

@app.route("/healthy_test")
def health():
    return jsonify(status="healthy"), 200

@app.route("/api/tasks")
def tasks():
    return jsonify(tasks=[
        {"id": 1, "title": "Set up CI/CD pipeline", "done": True},
        {"id": 2, "title": "Deploy to EKS", "done": False},
    ])

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
