import asyncio

import pytest
from temporalio.api.workflowservice.v1 import DescribeNamespaceRequest

from apps.core.temporal.client import create_client
from settings import get_temporal_settings

pytestmark = pytest.mark.config


async def test_temporal_client() -> None:
    settings = get_temporal_settings()

    async with asyncio.timeout(10):
        client = await create_client(settings)
        response = await client.workflow_service.describe_namespace(
            DescribeNamespaceRequest(namespace=settings.namespace),
        )

    assert client.namespace == settings.namespace
    assert response.namespace_info.name == settings.namespace
