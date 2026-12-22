
from flask import Flask, jsonify, Response, request
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST
import os
import time
import socket

app = Flask(__name__)

START_TIME = time.time()

# Total HTTP requests by method, endpoint and status
HTTP_REQUESTS = Counter(
    "http_requests_total",
    "Total number of HTTP requests",
    ["method", "endpoint", "status"]
)

# HTTP request duration in seconds
HTTP_REQUEST_DURATION = Histogram(
    "http_request_duration_seconds",
    "HTTP request duration in seconds",
    ["method", "endpoint"]
)


@app.before_request
def start_timer():
    request.start_time = time.time()


@app.after_request
def record_metrics(response):
    duration = time.time() - request.start_time

    HTTP_REQUESTS.labels(
        method=request.method,
        endpoint=request.path,
        status=response.status_code
    ).inc()

    HTTP_REQUEST_DURATION.labels(
        method=request.method,
        endpoint=request.path
    ).observe(duration)

    return response


@app.route("/")
def home():
    return jsonify({
        "application": "sre-production-platform",
        "message": "Application is running successfully",
        "hostname": socket.gethostname(),
        "status": "UP"
    })


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy"
    }), 200


@app.route("/ready")
def ready():
    return jsonify({
        "status": "ready"
    }), 200


@app.route("/info")
def info():
    return jsonify({
        "application": "sre-production-platform",
        "hostname": socket.gethostname(),
        "uptime_seconds": int(time.time() - START_TIME),
        "environment": os.getenv("ENVIRONMENT", "development")
    })


@app.route("/metrics")
def metrics():
    return Response(
        generate_latest(),
        mimetype=CONTENT_TYPE_LATEST
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
