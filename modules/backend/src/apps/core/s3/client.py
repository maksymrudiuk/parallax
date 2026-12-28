from boto3.session import Session
from botocore.client import BaseClient
from botocore.config import Config

from apps.conf.s3 import S3Settings


def create_client(settings: S3Settings) -> BaseClient:
    endpoint_url = str(settings.endpoint_url) if settings.endpoint_url else None
    config = Config(s3={"addressing_style": "path"}) if endpoint_url else None

    session = Session(
        aws_access_key_id=settings.access_key_id,
        aws_secret_access_key=(
            settings.secret_access_key.get_secret_value() if settings.secret_access_key else None
        ),
        aws_session_token=(
            settings.session_token.get_secret_value() if settings.session_token else None
        ),
    )

    return session.client(
        "s3",
        endpoint_url=endpoint_url,
        region_name=settings.default_region,
        config=config,
    )
