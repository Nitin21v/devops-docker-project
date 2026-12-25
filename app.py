
from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>Welcome to DevOps End-to-End Project</h1>
    <p>Application deployed using Docker on AWS EC2.</p>
    <h3>Learning CI/CD Checklist</h3>
    <ul>
        <li>AWS EC2</li>
        <li>Terraform</li>
        <li>Docker</li>
        <li>Jenkins</li>
        <li>GitHub Actions</li>
        <li>Prometheus and Grafana</li>
    </ul>
    """

@app.route("/health")
def health():
    return jsonify(status="healthy")

@app.route("/version")
def version():
    return jsonify(
        application="DevOps Flask App",
        version="1.1"
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

