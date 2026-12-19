"""Entry point: scrape the help center and sync the Gemini store."""
from __future__ import annotations

import argparse
import dataclasses
import logging
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "src"))

from kbsync.config import Settings, load_settings  # noqa: E402
from kbsync.markdown import filename, to_markdown  # noqa: E402
from kbsync.report import setup_logging  # noqa: E402
from kbsync.zendesk import ZendeskError, fetch_articles  # noqa: E402

log = logging.getLogger("kbsync")


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Sync help center to Gemini.")
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Do not call external services; the API key may be missing.",
    )
    parser.add_argument(
        "--scrape-only",
        action="store_true",
        help="Fetch articles and write Markdown files; no Gemini key needed.",
    )
    return parser.parse_args(argv)


def log_settings(settings: Settings) -> None:
    for field in dataclasses.fields(settings):
        if field.name == "gemini_api_key":
            value = "set" if settings.has_api_key else "missing"
        else:
            value = getattr(settings, field.name)
        log.info("%s = %s", field.name.upper(), value)


def scrape(settings: Settings) -> int:
    """Fetch articles, convert them and write one .md file each. Returns the count."""
    articles = fetch_articles(settings)
    out_dir = Path(settings.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    for article in articles:
        text = to_markdown(article, settings.help_center_url)
        (out_dir / filename(article)).write_text(text, encoding="utf-8")
    log.info("Wrote %d files to %s", len(articles), out_dir)
    return len(articles)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    setup_logging()
    settings = load_settings()
    log_settings(settings)
    if args.scrape_only:
        try:
            scrape(settings)
        except ZendeskError as exc:
            log.error("%s", exc)
            return 1
        return 0
    if not settings.has_api_key and not args.dry_run:
        log.error("GEMINI_API_KEY is missing. Set it in the environment or .env.")
        return 1
    log.info("Setup OK (dry_run=%s)", args.dry_run)
    return 0


if __name__ == "__main__":
    sys.exit(main())
