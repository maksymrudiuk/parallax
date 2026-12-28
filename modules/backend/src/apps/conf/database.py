from pydantic import PostgresDsn, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class DatabaseSettings(BaseSettings):
    model_config = SettingsConfigDict(
        env_prefix="DATABASE_",
        hide_input_in_errors=True,
    )

    url: PostgresDsn

    @field_validator("url")
    @classmethod
    def validate_driver(cls, url: PostgresDsn) -> PostgresDsn:
        if url.scheme != "postgresql+asyncpg":
            raise ValueError("Database URL must use the postgresql+asyncpg driver")
        return url
