from functools import lru_cache
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

ROOT_DIR = Path(__file__).resolve().parents[3]
BACKEND_DIR = ROOT_DIR / "backend"
UPLOAD_DIR = ROOT_DIR / "uploads"


class Settings(BaseSettings):
    APP_NAME: str = "AI Knowledge Assistant"
    ENVIRONMENT: str = "Development"
    LOG_LEVEL: str = "INFO"

    DATABASE_URL: str
    REDIS_URL: str

    JWT_SECRET: str

    GEMINI_API_KEY: str

    UPLOAD_DIR: str = "uploads"

    TRACING_ENABLED: bool = False

    model_config = SettingsConfigDict(
        env_file=ROOT_DIR / ".env", env_file_encoding="utf-8", extra="ignore"
    )


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
