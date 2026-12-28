from temporalio.client import Client

from apps.conf.temporal import TemporalSettings


async def create_client(settings: TemporalSettings) -> Client:
    return await Client.connect(settings.address, namespace=settings.namespace)
