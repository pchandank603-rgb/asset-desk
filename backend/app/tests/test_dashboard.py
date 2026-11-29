from .conftest import client


def test_dashboard():

    response = client.get("/dashboard")

    assert response.status_code == 200

    data = response.json()

    assert "status_counts" in data

    assert "country_counts" in data