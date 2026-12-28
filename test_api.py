from fastapi.testclient import TestClient
from api import app
from main import load_incidents

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}

def test_welcome():
    response = client.get("/welcome")
    assert response.status_code == 200
    assert response.json()["message"] == "Welcome to Incident Analyzer API"

def test_empty_incidents():
    response = client.post("/analyze", json=[])
    assert response.status_code == 400
    assert response.json()["detail"] == "Incident list cannot be empty"

def test_invalid_incidents_from_file():
    incidents = load_incidents("incidents.json")
    response = client.post("/analyze", json=incidents)
    assert response.status_code == 422

def test_summary():
    response = client.get("/summary")
    assert response.status_code == 200
    assert "total" in response.json()
    assert "open" in response.json()