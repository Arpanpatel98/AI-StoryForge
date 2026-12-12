"""Application configuration loaded from the project's .env file."""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parent.parent
ENV_FILE = PROJECT_ROOT / ".env"

# override=True so edits to .env are picked up when Streamlit reruns the script.
load_dotenv(ENV_FILE, override=True)

_PLACEHOLDER_PREFIXES = ("your_", "paste_", "<", "xxx")


def _get_float(name: str, default: float) -> float:
    try:
        return float(os.getenv(name, default))
    except (TypeError, ValueError):
        return default


def _get_int(name: str, default: int) -> int:
    try:
        return int(os.getenv(name, default))
    except (TypeError, ValueError):
        return default


@dataclass(frozen=True)
class Settings:
    """Typed view of the environment configuration."""

    gemini_api_key: str
    gemini_model: str
    default_temperature: float
    max_output_tokens: int
    app_name: str

    @property
    def has_valid_api_key(self) -> bool:
        key = self.gemini_api_key.strip()
        return bool(key) and not key.lower().startswith(_PLACEHOLDER_PREFIXES)


def get_settings() -> Settings:
    """Read settings fresh from the environment (re-loads .env each call)."""
    load_dotenv(ENV_FILE, override=True)
    return Settings(
        gemini_api_key=os.getenv("GEMINI_API_KEY", "").strip(),
        gemini_model=os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite").strip() or "gemini-3.5-flash-lite",
        default_temperature=_get_float("DEFAULT_TEMPERATURE", 0.9),
        max_output_tokens=_get_int("MAX_OUTPUT_TOKENS", 8192),
        app_name=os.getenv("APP_NAME", "StoryForge").strip() or "StoryForge",
    )
