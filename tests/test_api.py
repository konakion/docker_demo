import json
from iris_api.app import app

def test_health():
    client = app.test_client()
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json["status"] == "ok"

def test_predict_ok():
    client = app.test_client()
    payload = {"features": [5.1, 3.5, 1.4, 0.2]}
    r = client.post("/predict", data=json.dumps(payload), content_type="application/json")
    assert r.status_code == 200
    assert "class" in r.json
    assert "proba" in r.json
    assert len(r.json["proba"]) == 3