from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>Welcome to Raju Azure Application!</h1>
    <h2>Python Flask Application</h2>
    <p>Running successfully on Kubernetes AKS.</p>
    """

@app.route("/health")
def health():
    return jsonify({
        "status": "Healthy",
        "application": "Python Flask",
        "version": "1.0"
    })

@app.route("/api")
def api():
    return jsonify({
        "message": "Hello from Python Backend!",
        "technology": "Python Flask",
        "platform": "Azure Kubernetes Service"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
