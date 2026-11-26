"""Application environment configuration validated via Pydantic v2."""

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class EnvSettings(BaseSettings):
    """Typed environment variables loaded from `.env`."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    PORT: int = Field(default=5000, ge=1, le=65535)
    APP_ENV: str = Field(default="development")
    APP_URL: str = Field(default="http://localhost:5000")
    API_BASE_URL: str = Field(default="http://localhost:8000/api")


env = EnvSettings()
