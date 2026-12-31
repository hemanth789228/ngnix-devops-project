from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/api/")
def home():
    return jsonify({
        "message": "Hello from Flask API!",
        "status": "success"
    })


@app.route("/api/health")
def health():
    return jsonify({
        "status": "healthy",
        "service": "flask-backend"
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)