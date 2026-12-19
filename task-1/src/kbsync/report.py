"""Logging setup: timestamp, level, message, written to stdout."""
from __future__ import annotations

import json
import logging
import sys
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path

from kbsync.sync import Counts


def setup_logging(level: int = logging.INFO) -> None:
    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(
        logging.Formatter("%(asctime)s %(levelname)s %(message)s")
    )
    root = logging.getLogger()
    root.handlers = [handler]
    root.setLevel(level)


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
    status: str  # "ok" or "error"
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
        status="error" if error else "ok",
        error=error,
    )


def write_last_run(report: RunReport, path: Path = Path("last_run.json")) -> None:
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
