"""Logging setup: timestamp, level, message, written to stdout."""
from __future__ import annotations

import json
import logging
import sys
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path

from kbsync.sync import Counts


def setup_logging(level: int = logging.INFO, log_file: Path | None = None) -> None:
    """Log to stdout and, if given, to log_file (overwritten, so it holds this run only)."""
    formatter = logging.Formatter("%(asctime)s %(levelname)s %(message)s")
    handlers: list[logging.Handler] = [logging.StreamHandler(sys.stdout)]
    if log_file is not None:
        log_file.parent.mkdir(parents=True, exist_ok=True)
        handlers.append(logging.FileHandler(log_file, mode="w", encoding="utf-8"))
    for handler in handlers:
        handler.setFormatter(formatter)
    root = logging.getLogger()
    root.handlers = handlers
    root.setLevel(level)
    # Per-request lines from the HTTP and Google libraries drown out our own log.
    for noisy in ("httpx", "httpx2", "httpcore", "google_genai", "google"):
        logging.getLogger(noisy).setLevel(logging.WARNING)


@dataclass(frozen=True)
class RunReport:
    started_at: str
    finished_at: str
    duration_s: float
    articles_seen: int
    added: int
    updated: int
    skipped: int
    failed: int
    failures: list[str]
    chunks_estimate: int
    duplicates_removed: int
    status: str  # "ok", "partial" (some articles failed) or "error"
    error: str | None


def build_report(
    started: datetime,
    finished: datetime,
    articles_seen: int,
    counts: Counts | None,
    chunks_estimate: int = 0,
    error: str | None = None,
) -> RunReport:
    counts = counts or Counts()
    error = error or counts.aborted
    if error:
        status = "error"
    elif counts.failed:
        status = "partial"
    else:
        status = "ok"
    return RunReport(
        started_at=started.isoformat(),
        finished_at=finished.isoformat(),
        duration_s=round((finished - started).total_seconds(), 2),
        articles_seen=articles_seen,
        added=counts.added,
        updated=counts.updated,
        skipped=counts.skipped,
        failed=counts.failed,
        failures=counts.failures,
        chunks_estimate=chunks_estimate,
        duplicates_removed=counts.duplicates_removed,
        status=status,
        error=error,
    )


def write_last_run(report: RunReport, path: Path = Path("last_run.json")) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(asdict(report), indent=2) + "\n", encoding="utf-8")


def log_summary(report: RunReport) -> None:
    logging.getLogger("kbsync").info(
        "added=%d updated=%d skipped=%d failed=%d",
        report.added,
        report.updated,
        report.skipped,
        report.failed,
    )


def utcnow() -> datetime:
    return datetime.now(timezone.utc)
