from typing import List, Dict, Any
from pydantic import BaseModel, Field
from datetime import datetime
import uuid


class IntrusionEvent(BaseModel):
    event_id: str
    camera_id: str
    ts: datetime
    type: str
    payload: Dict[str, Any]


class IngestionBatch(BaseModel):
    tenant_id: str
    agent_id: str
    batch_id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    sent_at: datetime
    events: List[IntrusionEvent]
