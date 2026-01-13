import json
import logging

logger = logging.getLogger(__name__)


class MockQueuePublisher:
    async def publish(self, message):
        logger.info(
            "MOCK QUEUE PUBLISH",
            extra={"message": json.dumps(message)}
        )
