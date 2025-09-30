from app import app, EXTERNAL_API

def test_health_ok():
    client = app.test_client()
    r = client.get("/health")
    assert r.status_code == 200
    assert r.get_json()["status"] == "ok"

def test_chat_requires_message():
    client = app.test_client()
    r = client.post("/chat", json={})
    assert r.status_code == 400
    assert r.get_json()["error"] == "message is required"

def test_chat_with_external_api(requests_mock):
    requests_mock.get(EXTERNAL_API, json={"slip": {"advice": "Sé amable."}})
    client = app.test_client()
    r = client.post("/chat", json={"message": "hola bot"})
    assert r.status_code == 200
    data = r.get_json()
    assert "hola bot" in data["reply"]
    assert "Sé amable." in data["reply"]