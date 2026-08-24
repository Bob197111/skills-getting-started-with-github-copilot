from fastapi.testclient import TestClient

from src.app import app


def test_activities_include_ice_on_24_08_2026():
    client = TestClient(app)

    response = client.get("/activities")

    assert response.status_code == 200
    activities = response.json()
    assert "ice" in activities
    assert activities["ice"]["schedule"] == "24.08.2026"
