from abc import ABC, abstractmethod
from typing import Dict, Any


class QueuePublisher(ABC):

    @abstractmethod
    async def publish(self, message: Dict[str, Any]) -> None:
        pass
