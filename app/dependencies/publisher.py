# app/dependencies/publisher.py
from functools import lru_cache
from app.settings import settings
from app.messaging.service_bus import AzureServiceBusPublisher
from app.messaging.mock_queue import MockQueuePublisher


@lru_cache
def get_publisher():
    if settings.ENV == "prod":
        return AzureServiceBusPublisher()
    return MockQueuePublisher()
