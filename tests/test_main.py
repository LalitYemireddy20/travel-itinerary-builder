from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_create_trip():
    response = client.post("/trips", json={"message": "3 days in Tokyo in May"})
    assert response.status_code == 200
    assert response.json()["status"] == "received"


def test_rejects_short_message():
    response = client.post("/trips", json={"message": "hi"})
    assert response.status_code == 422