from fastapi import Header, HTTPException
from app.settings import settings


def authenticate(x_api_key: str = Header(...)):
    if x_api_key != settings.INGEST_API_KEY:
        raise HTTPException(status_code=401, detail="Unauthorized")
