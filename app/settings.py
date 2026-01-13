# app/settings.py
from pydantic import BaseSettings


class Settings(BaseSettings):
    ENV: str = "local"

    INGEST_API_KEY: str = "dev-key"

    SERVICE_BUS_CONNECTION_STRING: str = ""
    SERVICE_BUS_QUEUE_NAME: str = "intrusion-events"

    class Config:
        env_file = ".env"


settings = Settings()
