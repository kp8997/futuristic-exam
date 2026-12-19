"""Settings loaded from environment variables (and a .env file if present)."""
from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv


DEFAULT_OUTPUT_DIR = Path(__file__).resolve().parents[2]  # the task-1/ folder


@dataclass(frozen=True)
class Settings:
    gemini_api_key: str
    help_center_url: str
    locale: str
    store_display_name: str
    out_dir: str
    output_dir: str  # where last_run.json and last_run.log go
    chunk_tokens: int
    chunk_overlap: int
    min_articles: int
    model: str

    @property
    def has_api_key(self) -> bool:
        return bool(self.gemini_api_key)


def _get(name: str, default: str) -> str:
    # An empty value (e.g. a bare "NAME=" line in .env) falls back to the default.
    return os.environ.get(name) or default


def load_settings() -> Settings:
    load_dotenv()
    return Settings(
        # API_KEY is accepted as an alternative name when GEMINI_API_KEY is empty or unset.
        gemini_api_key=_get("GEMINI_API_KEY", os.environ.get("API_KEY", "")),
        help_center_url=_get("HELP_CENTER_URL", "https://support.optisigns.com"),
        locale=_get("LOCALE", "en-us"),
        store_display_name=_get("STORE_DISPLAY_NAME", "optibot-kb"),
        out_dir=_get("OUT_DIR", "articles"),
        output_dir=_get("OUTPUT_DIR", str(DEFAULT_OUTPUT_DIR)),
        chunk_tokens=int(_get("CHUNK_TOKENS", "400")),
        chunk_overlap=int(_get("CHUNK_OVERLAP", "40")),
        min_articles=int(_get("MIN_ARTICLES", "30")),
        model=_get("MODEL", "gemini-3.8-flash"),
    )
