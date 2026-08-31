import os
import json
import time
from flask import Flask, render_template, jsonify

app = Flask(__name__)

START_TIME = time.time()

@app.route("/")
def index():
    """Render the DevSecOps & Security Dashboard web application."""
    return render_template("index.html")

@app.route("/health")
def health():
    """Microservice health check endpoint for Cloud Run and Load Balancer probes."""
    uptime_seconds = int(time.time() - START_TIME)
    return jsonify({
        "status": "healthy",
        "service": "trivy-cloudbuild",
        "environment": os.getenv("ENVIRONMENT", "production"),
        "storage_bucket": os.getenv("GCS_BUCKET", "gs://$PROJECT_ID-trivy-reports"),
        "uptime": f"{uptime_seconds}s",
        "container": os.getenv("HOSTNAME", "local-container")
    }), 200

@app.route("/api/scan-results")
def scan_results():
    """Expose parsed Trivy container security scan results."""
    report_path = os.path.join(os.path.dirname(__file__), "trivy-report.json")
    
    if os.path.exists(report_path):
        try:
            with open(report_path, "r") as f:
                data = json.load(f)
                return jsonify(data), 200
        except Exception as e:
            return jsonify({"error": f"Failed to parse trivy-report.json: {str(e)}"}), 500
    
    # Fallback response if no scan report generated yet
    return jsonify({
        "SchemaVersion": 2,
        "ArtifactName": "asia-south1-docker.pkg.dev/demo/trivy-demo/my-app:latest",
        "ArtifactType": "container_image",
        "Results": [],
        "summary": "No trivy-report.json found on filesystem. Run Trivy scan to generate results."
    }), 200

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)
