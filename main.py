"""Entry point: scrape the help center and sync the Gemini store."""
from __future__ import annotations

import argparse
import dataclasses
import logging
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "src"))

from kbsync.config import Settings, load_settings  # noqa: E402
from kbsync.report import setup_logging  # noqa: E402

log = logging.getLogger("kbsync")


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Sync help center to Gemini.")
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Do not call external services; the API key may be missing.",
    )
    return parser.parse_args(argv)


def log_settings(settings: Settings) -> None:
    for field in dataclasses.fields(settings):
        if field.name == "gemini_api_key":
            value = "set" if settings.has_api_key else "missing"
        else:
            value = getattr(settings, field.name)
        log.info("%s = %s", field.name.upper(), value)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    setup_logging()
    settings = load_settings()
    log_settings(settings)
    if not settings.has_api_key and not args.dry_run:
        log.error("GEMINI_API_KEY is missing. Set it in the environment or .env.")
        return 1
    log.info("Setup OK (dry_run=%s)", args.dry_run)
    return 0


if __name__ == "__main__":
    sys.exit(main())
