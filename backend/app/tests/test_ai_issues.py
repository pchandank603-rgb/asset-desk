from .conftest import client


def test_ai_issues():

    response = client.get("/ai/issues")

    assert response.status_code == 200

    data = response.json()

    assert isinstance(data, list)