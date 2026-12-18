"""Accounts service: a minimal Flask app used by the CI/CD pipeline."""
from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def index():
    """Return basic information about the service."""
    return jsonify(name="Accounts REST API Service", version="1.0"), 200


@app.route("/health")
def health():
    """Return the health status used by OpenShift probes."""
    return jsonify(status="OK"), 200
