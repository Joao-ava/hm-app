from http import HTTPStatus

from fastapi.testclient import TestClient

from hm_app.app import app


def test_halth():
    client = TestClient(app)
    response = client.get("/health")
    assert response.status_code == HTTPStatus.OK
    assert response.json() == {"status": "ok"}
