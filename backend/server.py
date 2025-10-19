from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
import os
import logging
from pathlib import Path

# Import multiplier and AI explanation utilities
from utils.multiplier import multiply, ai_dot_product
from utils.ai_explainer import generate_explanation

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# Create Flask app
app = Flask(__name__)

# Configure CORS
CORS(app, resources={r"/api/*": {"origins": "*"}})

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


# Health check endpoint
@app.route('/api/', methods=['GET'])
def root():
    return jsonify({"message": "AI-Powered Signed Multiplier Visualizer API", "status": "running"})


# Main multiplication endpoint
@app.route('/api/multiply', methods=['POST'])
def multiply_numbers():
    """Perform signed multiplication with step-by-step visualization."""
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({"error": "No JSON data provided"}), 400
        
        num1 = data.get('num1')
        num2 = data.get('num2')
        algorithm = data.get('algorithm', 'standard')
        bits = data.get('bits', 8)
        
        # Validate inputs
        if num1 is None or num2 is None:
            return jsonify({"error": "num1 and num2 are required"}), 400
        
        # Convert to int if needed
        try:
            num1 = int(num1)
            num2 = int(num2)
            bits = int(bits)
        except ValueError:
            return jsonify({"error": "num1, num2, and bits must be integers"}), 400
        
        # Validate range
        max_val = (1 << (bits - 1)) - 1
        min_val = -(1 << (bits - 1))
        
        if not (min_val <= num1 <= max_val):
            return jsonify({
                "error": f"num1 must be between {min_val} and {max_val} for {bits}-bit representation"
            }), 400
        
        if not (min_val <= num2 <= max_val):
            return jsonify({
                "error": f"num2 must be between {min_val} and {max_val} for {bits}-bit representation"
            }), 400
        
        # Perform multiplication
        result = multiply(num1, num2, algorithm=algorithm, bits=bits)
        
        return jsonify(result), 200
        
    except ValueError as e:
        logger.error(f"ValueError in multiply endpoint: {e}")
        return jsonify({"error": str(e)}), 400
    except Exception as e:
        logger.error(f"Error in multiply endpoint: {e}")
        return jsonify({"error": "Internal server error"}), 500


# AI explanation endpoint
@app.route('/api/explain', methods=['POST'])
def explain_operation():
    """Generate AI-style explanation for an operation."""
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({"error": "No JSON data provided"}), 400
        
        operation_type = data.get('operation_type')
        operation_data = data.get('data', {})
        
        if not operation_type:
            return jsonify({"error": "operation_type is required"}), 400
        
        # Generate explanation
        explanation = generate_explanation(operation_type, operation_data)
        
        return jsonify({
            "explanation": explanation,
            "operation_type": operation_type
        }), 200
        
    except Exception as e:
        logger.error(f"Error in explain endpoint: {e}")
        return jsonify({"error": "Internal server error"}), 500


# Dot product endpoint (bonus feature)
@app.route('/api/ai-dot-product', methods=['POST'])
def calculate_dot_product():
    """Calculate dot product using signed multiplication (AI simulation)."""
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({"error": "No JSON data provided"}), 400
        
        weights = data.get('weights', [])
        inputs = data.get('inputs', [])
        bits = data.get('bits', 8)
        
        if len(weights) != len(inputs):
            return jsonify({"error": "Weights and inputs must have the same length"}), 400
        
        if len(weights) == 0:
            return jsonify({"error": "Weights and inputs cannot be empty"}), 400
        
        # Validate values
        max_val = (1 << (bits - 1)) - 1
        min_val = -(1 << (bits - 1))
        
        for i, val in enumerate(weights):
            if not (min_val <= val <= max_val):
                return jsonify({
                    "error": f"weight[{i}] must be between {min_val} and {max_val}"
                }), 400
        
        for i, val in enumerate(inputs):
            if not (min_val <= val <= max_val):
                return jsonify({
                    "error": f"input[{i}] must be between {min_val} and {max_val}"
                }), 400
        
        # Calculate dot product
        result = ai_dot_product(weights, inputs, bits=bits)
        
        return jsonify(result), 200
        
    except ValueError as e:
        logger.error(f"ValueError in dot product endpoint: {e}")
        return jsonify({"error": str(e)}), 400
    except Exception as e:
        logger.error(f"Error in dot product endpoint: {e}")
        return jsonify({"error": "Internal server error"}), 500


if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    debug = os.environ.get('FLASK_DEBUG', 'False').lower() == 'true'
    
    logger.info(f"Starting Flask server on port {port}")
    app.run(host='0.0.0.0', port=port, debug=debug)
