import os
from dataclasses import dataclass, field
from typing import List

@dataclass
class Settings:
    """Application configuration loaded from environment variables."""

    cors_allow_origins: List[str] = field(
        default_factory=lambda: os.getenv("CORS_ALLOW_ORIGINS", "*").split(",")
    )
    tryon_model_id: str = os.getenv("TRYON_MODEL_ID", "")
    tryon_model_dir: str = os.getenv("TRYON_MODEL_DIR", "/app/app/assets/models")

settings = Settings()
