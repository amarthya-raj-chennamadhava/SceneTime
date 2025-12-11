from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # Allows the API to be called from anywhere

@app.route('/')
def home():
    return "🎬 SceneTime API is Running!"

@app.route('/estimate', methods=['POST'])
def estimate_scene():
    data = request.json
    
    # 1. Get Inputs (default to 0 if missing)
    word_count = data.get('word_count', 0)
    action_heavy = data.get('action_heavy', False)  # True/False

    # 2. Logic: Standard rule is 1 page (~250 words) = 1 minute
    # If action-heavy, it takes longer to shoot but plays faster/slower depending on editing.
    # Let's assume action takes 1.5x production effort.
    
    estimated_minutes = word_count / 250
    production_cost_per_minute = 10000  # Example budget constant (₹10k per min)

    if action_heavy:
        production_cost_per_minute *= 1.5

    total_cost = estimated_minutes * production_cost_per_minute

    # 3. Return JSON Response
    return jsonify({
        "status": "success",
        "inputs": {
            "word_count": word_count,
            "type": "Action" if action_heavy else "Dialogue"
        },
        "estimates": {
            "screen_time_minutes": round(estimated_minutes, 2),
            "estimated_budget_inr": round(total_cost, 0),
            "production_notes": "High budget variance due to stunts." if action_heavy else "Standard dialogue coverage."
        }
    })

if __name__ == '__main__':
    app.run(debug=True, port=5001)