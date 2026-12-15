
from flask import Flask, jsonify
from datetime import datetime, timezone
import os

app = Flask(__name__)


@app.route("/")
def home():
    return jsonify({
        "project": "DeployFlow",
        "message": "Backend is running successfully!",
        "status": "online"
    })


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy"
    })


@app.route("/deployment")
def deployment():
    return jsonify({
        "project": "DeployFlow",
        "deployment_status": "not_deployed",
        "environment": "development",
        "last_checked": datetime.now(timezone.utc).isoformat()
    })


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000)),
        debug=False
    )
