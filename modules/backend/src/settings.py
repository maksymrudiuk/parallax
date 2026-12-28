from apps.conf.app import AppSettings
from apps.conf.database import DatabaseSettings
from apps.conf.s3 import S3Settings
from apps.conf.temporal import TemporalSettings

settings = AppSettings()


def get_database_settings() -> DatabaseSettings:
    return DatabaseSettings()


def get_temporal_settings() -> TemporalSettings:
    return TemporalSettings()


def get_s3_settings() -> S3Settings:
    return S3Settings()
