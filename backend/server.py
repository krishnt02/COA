from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
import os
import logging

# Import multiplier and AI explanation utilities
from utils.multiplier import multiply
from utils.ai_explainer import generate_explanation


# Load environment variables if present
load_dotenv(os.path.join(os.path.dirname(__file__), ".env"))

app = Flask(__name__)
CORS(
    app,
    resources={r"/api/*": {"origins": os.environ.get("CORS_ORIGINS", "*").split(",")}},
)


@app.route("/api/", methods=["GET"])
def root():
    return jsonify({"message": "Signed Multiplier Flask API"})


@app.route("/api/multiply", methods=["POST"])
def multiply_numbers():
    """Perform signed multiplication with step-by-step visualization."""
    try:
        data = request.get_json(force=True, silent=False) or {}
        num1 = data.get("num1")
        num2 = data.get("num2")
        algorithm = (data.get("algorithm") or "standard").lower()
        bits = int(data.get("bits") or 8)

        if not isinstance(num1, int) or not isinstance(num2, int):
            return (
                jsonify({"error": "num1 and num2 must be integers"}),
                400,
            )

        if algorithm not in {"standard", "booths"}:
            return (
                jsonify({"error": "algorithm must be 'standard' or 'booths'"}),
                400,
            )

        max_val = (1 << (bits - 1)) - 1
        min_val = -(1 << (bits - 1))
        if not (min_val <= num1 <= max_val):
            return (
                jsonify(
                    {
                        "error": f"num1 must be between {min_val} and {max_val} for {bits}-bit representation",
                    }
                ),
                400,
            )
        if not (min_val <= num2 <= max_val):
            return (
                jsonify(
                    {
                        "error": f"num2 must be between {min_val} and {max_val} for {bits}-bit representation",
                    }
                ),
                400,
            )

        result = multiply(num1, num2, algorithm=algorithm, bits=bits)
        return jsonify(result)
    except Exception as e:
        app.logger.exception("Error in /api/multiply")
        return jsonify({"error": "Internal server error"}), 500


@app.route("/api/explain", methods=["POST"])
def explain_operation():
    """Generate AI-style explanation for an operation."""
    try:
        data = request.get_json(force=True, silent=False) or {}
        operation_type = data.get("operation_type")
        payload = data.get("data") or {}

        if not operation_type:
            return jsonify({"error": "operation_type is required"}), 400

        explanation = generate_explanation(operation_type, payload)
        return jsonify({"explanation": explanation, "operation_type": operation_type})
    except Exception:
        app.logger.exception("Error in /api/explain")
        return jsonify({"error": "Internal server error"}), 500


if __name__ == "__main__":
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    )
    host = os.environ.get("HOST", "127.0.0.1")
    port = int(os.environ.get("PORT", 5000))
    debug = os.environ.get("FLASK_DEBUG", "true").lower() == "true"
    app.run(host=host, port=port, debug=debug)