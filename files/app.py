from flask import Flask, request, jsonify
from model import FailurePredictor
import joblib

app = Flask(__name__)
predictor = FailurePredictor()

@app.route("/")
def home():
    return "Flask is working!"


@app.route('/predict', methods=['POST'])
def predict():
    data = request.json
    features = [
        data.get("vibration",0),
        data.get("temperature",0),
        data.get("pressure",0),
        data.get("flow",0)
    ]
    prob = predictor.predict_failure(features)
    return jsonify({"failure_probability": float(prob)})

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=True, use_reloader=False)