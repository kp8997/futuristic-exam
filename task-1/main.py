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
from google import genai  # noqa: E402

from kbsync.report import (  # noqa: E402
    build_report,
    log_summary,
    setup_logging,
    utcnow,
    write_last_run,
)
from kbsync.store import GeminiStore, get_or_create_store  # noqa: E402
from kbsync.sync import sync  # noqa: E402
from kbsync.zendesk import ZendeskError, fetch_articles  # noqa: E402

log = logging.getLogger("kbsync")


def positive_int(text: str) -> int:
    value = int(text)
    if value < 1:
        raise argparse.ArgumentTypeError("must be 1 or more")
    return value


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
    parser.add_argument(
        "--upload-all",
        action="store_true",
        help="Same as running with no flag: sync the Gemini store (kept for older commands).",
    )
    parser.add_argument(
        "--limit",
        type=positive_int,
        help="Only process the first N articles (for trial runs).",
    )
    args = parser.parse_args(argv)
    return args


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


def upload_all(settings: Settings, limit: int | None) -> int:
    """Scrape, convert, sync and report. Always writes last_run.json. Returns the exit code."""
    started = utcnow()
    report_path = Path(settings.output_dir) / "last_run.json"
    articles: list = []
    counts = None
    error = None
    try:
        articles = fetch_articles(settings)
        if limit is not None:
            articles = articles[:limit]
        client = genai.Client(api_key=settings.gemini_api_key)
        store = GeminiStore(
            client,
            get_or_create_store(client, settings.store_display_name),
            settings.chunk_tokens,
            settings.chunk_overlap,
        )
        counts = sync(
            articles,
            store,
            Path(settings.out_dir),
            settings.help_center_url,
            (settings.chunk_tokens, settings.chunk_overlap),
        )
    except Exception as exc:  # the report must be written whatever went wrong
        log.exception("Run failed")
        error = f"{type(exc).__name__}: {exc}"
    chunks = counts.chunks_estimate if counts else 0
    if counts:
        log.info("Files uploaded: %d", counts.added + counts.updated)
        log.info("Chunks (estimate): %d", chunks)
    report = build_report(started, utcnow(), len(articles), counts, chunks, error)
    write_last_run(report, report_path)
    log_summary(report)
    return 0 if report.status == "ok" else 1


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    settings = load_settings()
    setup_logging(log_file=Path(settings.output_dir) / "last_run.log")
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
    if args.dry_run:
        log.info("Setup OK (dry_run=True)")
        return 0
    return upload_all(settings, args.limit)


if __name__ == "__main__":
    sys.exit(main())
