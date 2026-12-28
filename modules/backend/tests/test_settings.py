import pytest
from pydantic import ValidationError
from pytest import MonkeyPatch

from apps.conf.app import AppSettings
from apps.conf.database import DatabaseSettings
from apps.conf.s3 import S3Settings
from apps.conf.temporal import TemporalSettings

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


def test_temporal_settings_from_environment(monkeypatch: MonkeyPatch) -> None:
    monkeypatch.setenv("TEMPORAL_ADDRESS", "localhost:7233")
    monkeypatch.setenv("TEMPORAL_NAMESPACE", "test")

    settings = TemporalSettings()

    assert settings.address == "localhost:7233"
    assert settings.namespace == "test"


def test_default_temporal_namespace(monkeypatch: MonkeyPatch) -> None:
    monkeypatch.setenv("TEMPORAL_ADDRESS", "localhost:7233")
    monkeypatch.delenv("TEMPORAL_NAMESPACE", raising=False)

    assert TemporalSettings().namespace == "default"


def test_temporal_address_is_required(monkeypatch: MonkeyPatch) -> None:
    monkeypatch.delenv("TEMPORAL_ADDRESS", raising=False)

    with pytest.raises(ValidationError, match="address"):
        TemporalSettings()


def test_s3_settings_from_environment(monkeypatch: MonkeyPatch) -> None:
    monkeypatch.setenv("AWS_ENDPOINT_URL", "http://floci:4566")
    monkeypatch.setenv("AWS_DEFAULT_REGION", "us-east-1")
    monkeypatch.setenv("AWS_ACCESS_KEY_ID", "test-access-key")
    monkeypatch.setenv("AWS_SECRET_ACCESS_KEY", "test-secret-key")
    monkeypatch.setenv("AWS_SESSION_TOKEN", "test-session-token")

    settings = S3Settings()

    assert str(settings.endpoint_url) == "http://floci:4566/"
    assert settings.default_region == "us-east-1"
    assert settings.access_key_id == "test-access-key"
    assert settings.secret_access_key is not None
    assert settings.secret_access_key.get_secret_value() == "test-secret-key"
    assert settings.session_token is not None
    assert settings.session_token.get_secret_value() == "test-session-token"


def test_s3_credentials_are_optional(monkeypatch: MonkeyPatch) -> None:
    monkeypatch.setenv("AWS_DEFAULT_REGION", "us-east-1")
    monkeypatch.delenv("AWS_ACCESS_KEY_ID", raising=False)
    monkeypatch.delenv("AWS_SECRET_ACCESS_KEY", raising=False)
    monkeypatch.delenv("AWS_SESSION_TOKEN", raising=False)

    settings = S3Settings()

    assert settings.access_key_id is None
    assert settings.secret_access_key is None
    assert settings.session_token is None


def test_s3_endpoint_is_optional(monkeypatch: MonkeyPatch) -> None:
    monkeypatch.delenv("AWS_ENDPOINT_URL", raising=False)
    monkeypatch.setenv("AWS_DEFAULT_REGION", "us-east-1")

    assert S3Settings().endpoint_url is None


def test_s3_endpoint_requires_http_url(monkeypatch: MonkeyPatch) -> None:
    monkeypatch.setenv("AWS_ENDPOINT_URL", "ftp://floci:4566")
    monkeypatch.setenv("AWS_DEFAULT_REGION", "us-east-1")

    with pytest.raises(ValidationError, match="endpoint_url"):
        S3Settings()


def test_s3_region_is_required(monkeypatch: MonkeyPatch) -> None:
    monkeypatch.delenv("AWS_DEFAULT_REGION", raising=False)

    with pytest.raises(ValidationError, match="default_region"):
        S3Settings()
