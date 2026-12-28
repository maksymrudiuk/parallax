from litestar.status_codes import HTTP_200_OK
from litestar.testing import TestClient

from main import app


def test_health() -> None:
    with TestClient(app=app) as client:
        response = client.get("/health")

    assert response.status_code == HTTP_200_OK
    assert response.json() == {"status": "ok"}
