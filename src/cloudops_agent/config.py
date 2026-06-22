"""Environment-backed application configuration."""

from __future__ import annotations

from pathlib import Path

from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Configuration loaded from environment variables or a local .env file."""

    nebius_api_key: SecretStr | None = Field(default=None, alias="NEBIUS_API_KEY")
    nebius_model: str | None = Field(default=None, alias="NEBIUS_MODEL")
    nebius_base_url: str = Field(
        default="https://api.tokenfactory.nebius.com/v1/",
        alias="NEBIUS_BASE_URL",
    )
    data_dir: Path = Field(default=Path("data"), alias="DATA_DIR")
    incident_memory_path: Path = Field(
        default=Path("data/incident_history.json"),
        alias="INCIDENT_MEMORY_PATH",
    )
    log_level: str = Field(default="INFO", alias="LOG_LEVEL")

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
        case_sensitive=False,
    )

    def require_nebius_credentials(self) -> tuple[str, str]:
        """Return the key and model, or raise an actionable configuration error."""

        if self.nebius_api_key is None or not self.nebius_api_key.get_secret_value().strip():
            raise RuntimeError("NEBIUS_API_KEY is required before making model calls")
        if self.nebius_model is None or not self.nebius_model.strip():
            raise RuntimeError("NEBIUS_MODEL is required before making model calls")
        return self.nebius_api_key.get_secret_value(), self.nebius_model.strip()


def get_settings() -> Settings:
    """Construct settings at the application boundary."""

    return Settings()
