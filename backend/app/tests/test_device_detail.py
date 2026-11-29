from .conftest import client


def test_device_detail():

    response = client.get("/devices/1")

    assert response.status_code == 200

    data = response.json()

    assert "asset_tag" in data