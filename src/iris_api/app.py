from flask import Flask, request, jsonify
from .model import predict

app = Flask(__name__)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/predict")
def predict_route():
    data = request.get_json(force=True)
    features = data.get("features")

    if not isinstance(features, list) or len(features) != 4:
        return jsonify({"error": "features must be a list of length 4"}), 400

    y, proba = predict(features)
    return jsonify({"class": y, "proba": proba})

if __name__ == "__main__":
    # wichtig: 0.0.0.0 für Container!
    app.run(host="0.0.0.0", port=5000, debug=False)