"""
Flask Application — Lab 04: Docker Essentials
==============================================
A simple Flask web application used to demonstrate
containerization with Docker, multi-stage builds,
and Docker Hub publishing.
"""

from flask import Flask

app = Flask(__name__)

@app.route("/")
def hello_world():
    """Root endpoint — returns a greeting message."""
    return "<p>Hello, World!</p>"

@app.route("/health")
def health():
    """Health check endpoint for container monitoring."""
    return "OK"

if __name__ == "__main__":
    # Listen on all interfaces (0.0.0.0) so Docker can route traffic
    app.run(host='0.0.0.0', port=5000)