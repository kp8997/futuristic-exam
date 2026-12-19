import json
import logging
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from kbsync.report import build_report, log_summary, setup_logging, write_last_run  # noqa: E402
from kbsync.sync import Counts  # noqa: E402

START = datetime(2026, 1, 1, 12, 0, 0, tzinfo=timezone.utc)


def test_ok_report_written_as_json(tmp_path):
    report = build_report(START, START + timedelta(seconds=12.5), 399, Counts(5, 2, 392), 800)
    path = tmp_path / "last_run.json"
    write_last_run(report, path)
    data = json.loads(path.read_text())
    assert data["status"] == "ok" and data["error"] is None
    assert (data["added"], data["updated"], data["skipped"]) == (5, 2, 392)
    assert data["duration_s"] == 12.5
    assert data["articles_seen"] == 399 and data["chunks_estimate"] == 800
    assert set(data) == {
        "started_at", "finished_at", "duration_s", "articles_seen", "added",
        "updated", "skipped", "failed", "failures", "chunks_estimate", "duplicates_removed", "status",
        "error",
    }


def test_error_report_has_zero_counts():
    report = build_report(START, START, 0, None, error="boom")
    assert report.status == "error" and report.error == "boom"
    assert report.added == report.updated == report.skipped == 0


def test_summary_line(caplog):
    report = build_report(START, START, 3, Counts(1, 1, 1))
    with caplog.at_level(logging.INFO, logger="kbsync"):
        log_summary(report)
    assert "added=1 updated=1 skipped=1 failed=0" in caplog.text


def test_failures_are_counted_in_report():
    counts = Counts(added=1, failed=1, failures=["7: boom"])
    report = build_report(START, START, 2, counts)
    assert report.failed == 1 and report.failures == ["7: boom"]


def test_status_partial_when_some_failed_and_error_when_aborted():
    assert build_report(START, START, 2, Counts(failed=1, failures=["7: x"])).status == "partial"
    aborted = build_report(START, START, 2, Counts(aborted="quota exhausted"))
    assert aborted.status == "error" and aborted.error == "quota exhausted"


def test_log_file_holds_only_this_run(tmp_path):
    path = tmp_path / "out" / "last_run.log"
    for message in ("first run", "second run"):
        setup_logging(log_file=path)
        logging.getLogger("kbsync").info(message)
        logging.shutdown()
    assert "second run" in path.read_text() and "first run" not in path.read_text()


def test_request_logs_are_quiet(tmp_path):
    setup_logging(log_file=tmp_path / "run.log")
    assert logging.getLogger("httpx").getEffectiveLevel() == logging.WARNING
    assert logging.getLogger("kbsync").getEffectiveLevel() == logging.INFO
