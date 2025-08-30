# backend/app/config/settings.py
from __future__ import annotations
from typing import List, Optional
from pydantic import Field, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    # ---- Mode & Provider ----
    DEBUG_MODE: bool = Field(default=True, description="Mock IA, logs verbeux, CORS large")
    PROVIDER: str = Field(default="openai")  # openai | deepseek | ollama
    API_BASE_URL: str = Field(default="")    # override sinon valeur par défaut du provider

    # ---- OpenAI ----
    OPENAI_API_KEY: Optional[str] = None
    OPENAI_MODEL: str = "gpt-4o-mini"

    # ---- DeepSeek ----
    DEEPSEEK_API_KEY: Optional[str] = None
    DEEPSEEK_MODEL: str = "deepseek-chat"

    # ---- Ollama ----
    OLLAMA_MODEL: str = "llama3.1:8b"

    # ---- Génération ----
    TEMPERATURE: float = Field(default=0.7, ge=0.0, le=2.0)
    MAX_TOKENS: int = Field(default=1000, gt=0, le=32768)

    # ---- Réseau ----
    REQUEST_TIMEOUT: float = 30.0
    RETRIES: int = 2

    # ---- CORS ----
    FRONTEND_ORIGINS: List[str] = ["http://127.0.0.1:5173"]

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    @model_validator(mode="after")
    def _validate_prod_keys(self) -> "Settings":
        """En prod (DEBUG_MODE=False), exige la clé du provider choisi."""
        if not self.DEBUG_MODE:
            p = self.PROVIDER.lower()
            if p == "openai" and not self.OPENAI_API_KEY:
                raise ValueError("OPENAI_API_KEY requis quand DEBUG_MODE=false et PROVIDER=openai.")
            if p == "deepseek" and not self.DEEPSEEK_API_KEY:
                raise ValueError("DEEPSEEK_API_KEY requis quand DEBUG_MODE=false et PROVIDER=deepseek.")
            # Ollama n'a pas besoin de clé (local)
        return self

settings = Settings()
