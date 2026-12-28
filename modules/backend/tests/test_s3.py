from http import HTTPStatus

import pytest

from apps.core.s3.client import create_client
from settings import get_s3_settings

pytestmark = pytest.mark.config


def test_s3_client() -> None:
    settings = get_s3_settings()
    assert settings.endpoint_url is not None, "A local S3 endpoint is required for this test"

    client = create_client(settings)
    try:
        response = client.list_buckets()
    finally:
        client.close()

    assert response["ResponseMetadata"]["HTTPStatusCode"] == HTTPStatus.OK
    assert isinstance(response["Buckets"], list)
