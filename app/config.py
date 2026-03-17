"""Application configuration settings."""

from typing import ClassVar

from pydantic_settings import BaseSettings, SettingsConfigDict


class ApiSettings(BaseSettings):
    """Application settings loaded from environment variables."""

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    model_path: str = "./model/model_bundle.joblib"
    debug: bool = False


settings: ClassVar[ApiSettings] = ApiSettings()
