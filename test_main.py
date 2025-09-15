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


def test_weather_spain():
        """
        Test the /weather/Spain endpoint to ensure it returns a 200 status and valid data for Spain.
        """
        response = client.get("/weather/Spain")
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, dict)
        assert data.get("country") == "Spain"