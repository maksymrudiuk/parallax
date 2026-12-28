from apps.conf.app import AppSettings
from apps.conf.database import DatabaseSettings
from apps.conf.temporal import TemporalSettings

settings = AppSettings()


def get_database_settings() -> DatabaseSettings:
    return DatabaseSettings()


def get_temporal_settings() -> TemporalSettings:
    return TemporalSettings()
