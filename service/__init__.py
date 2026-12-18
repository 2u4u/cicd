"""Accounts service: a minimal Flask app used by the CI/CD pipeline."""
import logging
import os

from flask import Flask, jsonify

PORT = int(os.getenv("PORT", "8000"))

app = Flask(__name__)

# Send Flask's log messages through gunicorn's handlers so they appear in the pod logs
gunicorn_logger = logging.getLogger("gunicorn.error")
if gunicorn_logger.handlers:
    app.logger.handlers = gunicorn_logger.handlers
    app.logger.setLevel(gunicorn_logger.level)

app.logger.info(70 * "*")
app.logger.info("  SERVICE RUNNING  ".center(70, "*"))
app.logger.info(70 * "*")
app.logger.info("Accounts service listening on port %d", PORT)


@app.route("/")
def index():
    """Return basic information about the service."""
    return jsonify(name="Accounts REST API Service", version="1.0"), 200


@app.route("/health")
def health():
    """Return the health status used by OpenShift probes."""
    return jsonify(status="OK"), 200
