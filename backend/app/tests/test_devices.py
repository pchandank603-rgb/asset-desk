from .conftest import client


def test_devices():

    response = client.get("/devices")

    assert response.status_code == 200

    data = response.json()

    assert isinstance(data, list)