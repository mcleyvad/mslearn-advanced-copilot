from main import app
from fastapi.testclient import TestClient

client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200


def test_countries():
    response = client.get("/countries")
    assert response.status_code == 200
    assert sorted(response.json()) == ["England", "France", "Germany", "Italy", "Peru", "Portugal", "Spain"]


def test_historical_spain():
    response = client.get("/historical")
    assert response.status_code == 200
    data = response.json()
    assert "Spain" in data
    assert "Seville" in data["Spain"]