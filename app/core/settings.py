from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field

class Settings(BaseSettings):
    # ---------------- App ----------------
    app_name: str = "Document Insights API"

    # ---------------- Database ----------------
    mongodb_url: str = "mongodb://mongo:27017"
    db_name: str = "documents_db"

    # ---------------- Redis ----------------
    redis_url: str = "redis://127.0.0.1:6379"  # ✅ fixed for local Mac

    # ---------------- Cache ----------------
    cache_ttl: int = Field(default=3600, ge=60)

    # ---------------- Settings Config ----------------
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

# Singleton instance
settings = Settings()