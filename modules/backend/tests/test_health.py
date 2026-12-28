import pytest
from litestar.status_codes import HTTP_200_OK
from litestar.testing import TestClient
from pytest import MonkeyPatch

from main import app

pytestmark = pytest.mark.health


def test_health(monkeypatch: MonkeyPatch) -> None:
    monkeypatch.setenv("DATABASE_URL", "postgresql+asyncpg://test:test@localhost:5432/test")

    with TestClient(app=app) as client:
        response = client.get("/health")

    assert response.status_code == HTTP_200_OK
    assert response.json() == {"status": "ok"}
