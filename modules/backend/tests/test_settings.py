import pytest
from pydantic import ValidationError
from pytest import MonkeyPatch

from apps.conf.app import AppSettings
from apps.conf.database import DatabaseSettings

pytestmark = pytest.mark.config


def test_default_debug_setting(monkeypatch: MonkeyPatch) -> None:
    monkeypatch.delenv("APP_DEBUG", raising=False)

    assert AppSettings().debug is False


def test_debug_setting_from_environment(monkeypatch: MonkeyPatch) -> None:
    monkeypatch.setenv("APP_DEBUG", "true")

    assert AppSettings().debug is True


def test_database_url_from_environment(monkeypatch: MonkeyPatch) -> None:
    url = "postgresql+asyncpg://test:test@localhost:5432/test"
    monkeypatch.setenv("DATABASE_URL", url)

    assert str(DatabaseSettings().url) == url


def test_database_url_requires_asyncpg(monkeypatch: MonkeyPatch) -> None:
    monkeypatch.setenv("DATABASE_URL", "postgresql://test:test@localhost:5432/test")

    with pytest.raises(ValidationError, match=r"must use the postgresql\+asyncpg driver"):
        DatabaseSettings()
