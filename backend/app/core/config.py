"""Application configuration for Hyderabad Digital Twin (SQLite ONLY)."""

from __future__ import annotations

from functools import lru_cache
from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Strongly typed runtime configuration loaded from env or defaults."""

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    app_name: str = "Hyderabad Digital Twin"
    app_version: str = "1.0.0"
    environment: str = "development"
    debug: bool = False

    # Exclusive SQLite persistence
    sqlite_db_path: str = "backend/data/hyderabad_twin.db"
    sqlite_backup_dir: str = "backend/backups"
    ml_artifacts_dir: str = "backend/artifacts"

    # Security
    secret_key: str = "hyderabad-digital-twin-dev-secret-change-in-production-2026"
    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = 120
    rate_limit_requests_per_minute: int = 240

    # CORS
    cors_origins: str = "http://localhost:5173,http://127.0.0.1:5173,http://localhost:4173"

    # Data seeding defaults
    seed_default_data: bool = True

    @property
    def cors_origin_list(self) -> list[str]:
        return [item.strip() for item in self.cors_origins.split(",") if item.strip()]

    @property
    def sqlite_url(self) -> str:
        path = Path(self.sqlite_db_path)
        if not path.is_absolute():
            path = Path.cwd() / path
        path.parent.mkdir(parents=True, exist_ok=True)
        return f"sqlite:///{path.as_posix()}"


@lru_cache
def get_settings() -> Settings:
    return Settings()
