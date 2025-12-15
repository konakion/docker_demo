from pathlib import Path
import joblib

# Wir sind hier: /app/src/iris_api/model.py (im Container)
# -> Projekt-Root ist /app
PROJECT_ROOT = Path(__file__).resolve().parents[2]   # /app

MODEL_PATH = PROJECT_ROOT / "models" / "iris.joblib"

_model = None

def get_model():
    global _model
    if _model is None:
        _model = joblib.load(MODEL_PATH)
    return _model

def predict(features):
    model = get_model()
    pred = model.predict([features])[0]
    proba = model.predict_proba([features])[0].tolist()
    return int(pred), proba