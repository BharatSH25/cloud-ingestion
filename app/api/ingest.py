# app/api/ingest.py
from fastapi import APIRouter, Depends
from datetime import datetime
import uuid
import logging

from app.schemas.ingestion import IngestionBatch
from app.auth.api_key import authenticate
from app.dependencies.publisher import get_publisher

router = APIRouter()
logger = logging.getLogger("ingestion")


@router.post("/ingest")
async def ingest_events(
    batch: IngestionBatch,
    _=Depends(authenticate),
    publisher=Depends(get_publisher)
):
    ingestion_id = str(uuid.uuid4())
    idempotency_key = f"{batch.tenant_id}:{batch.batch_id}"

    message = {
        "ingestion_id": ingestion_id,
        "idempotency_key": idempotency_key,
        "tenant_id": batch.tenant_id,
        "agent_id": batch.agent_id,
        "batch_id": batch.batch_id,
        "received_at": datetime.utcnow().isoformat(),
        "events": [e.dict() for e in batch.events],
        "schema_version": 1,
    }

    await publisher.publish(message)

    logger.info(
        "ingestion_accepted",
        extra={
            "ingestion_id": ingestion_id,
            "tenant_id": batch.tenant_id,
            "batch_id": batch.batch_id,
            "event_count": len(batch.events)
        }
    )

    return {
        "status": "accepted",
        "ingestion_id": ingestion_id,
        "batch_id": batch.batch_id
    }
