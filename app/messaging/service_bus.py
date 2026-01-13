import json
from azure.servicebus.aio import ServiceBusClient
from azure.servicebus import ServiceBusMessage
from app.settings import settings


class AzureServiceBusPublisher:
    def __init__(self):
        self.client = ServiceBusClient.from_connection_string(
            settings.SERVICE_BUS_CONNECTION_STRING
        )
        self.queue_name = settings.SERVICE_BUS_QUEUE_NAME

    async def publish(self, message):
        async with self.client:
            sender = self.client.get_queue_sender(queue_name=self.queue_name)
            async with sender:
                msg = ServiceBusMessage(json.dumps(message))
                await sender.send_messages(msg)
