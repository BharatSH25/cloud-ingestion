# app/main.py
from fastapi import FastAPI
from app.api.ingest import router as ingest_router
from app.api.health import router as health_router
from app.observability.middleware import logging_middleware

app = FastAPI(title="Cloud Ingestion Service")

app.middleware("http")(logging_middleware)

app.include_router(health_router)
app.include_router(ingest_router, prefix="/api/v1", tags=["ingestion"])
