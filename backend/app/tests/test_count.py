from .conftest import client


def test_count():

    response = client.get("/count")

    assert response.status_code == 200

    data = response.json()

    assert "total_devices" in data