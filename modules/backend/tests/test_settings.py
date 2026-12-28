from pytest import MonkeyPatch

from apps.conf.app import AppSettings


def test_default_debug_setting(monkeypatch: MonkeyPatch) -> None:
    monkeypatch.delenv("APP_DEBUG", raising=False)

    assert AppSettings().debug is False


def test_debug_setting_from_environment(monkeypatch: MonkeyPatch) -> None:
    monkeypatch.setenv("APP_DEBUG", "true")

    assert AppSettings().debug is True
