from apps.conf.app import AppSettings
from apps.conf.database import DatabaseSettings

settings = AppSettings()


def get_database_settings() -> DatabaseSettings:
    return DatabaseSettings()
