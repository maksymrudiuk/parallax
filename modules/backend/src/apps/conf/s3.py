from pydantic import AnyHttpUrl, Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class S3Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="AWS_", hide_input_in_errors=True)

    endpoint_url: AnyHttpUrl | None = None
    default_region: str = Field(min_length=1)

    # Boto3 can resolve these credentials itself; expose them for typed configuration.
    # When omitted, Boto3 uses its standard credential provider chain.
    access_key_id: str | None = None
    secret_access_key: SecretStr | None = None
    session_token: SecretStr | None = None
