from flask import Flask, jsonify, request
from flask_cors import CORS
import os

app = Flask(__name__)

# Configuration
app.config["SECRET_KEY"] = os.environ.get(
    "SECRET_KEY", "dev-secret-key-change-in-production"
)
app.config["DEBUG"] = os.environ.get("FLASK_DEBUG", "True") == "True"

# Enable CORS for frontend communication
CORS(app, resources={r"/api/*": {"origins": "*"}})


# Routes
@app.route("/")
def index():
    """Root endpoint"""
    return jsonify({"message": "Welcome to Auto Udemy API", "status": "running"})


@app.route("/api/health")
def health():
    """Health check endpoint"""
    return jsonify({"status": "healthy", "service": "auto-udemy-backend"}), 200


@app.route("/api/example", methods=["GET"])
def get_example():
    """Example GET endpoint"""
    return jsonify({"message": "This is an example GET endpoint", "data": []}), 200


@app.route("/api/example", methods=["POST"])
def post_example():
    """Example POST endpoint"""
    data = request.get_json()

    if not data:
        return jsonify({"error": "No data provided"}), 400

    return jsonify({"message": "Data received successfully", "received": data}), 201


# Error handlers
@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return (
        jsonify(
            {"error": "Not found", "message": "The requested resource was not found"}
        ),
        404,
    )


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return (
        jsonify(
            {
                "error": "Internal server error",
                "message": "An unexpected error occurred",
            }
        ),
        500,
    )


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=app.config["DEBUG"])
