import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent.parent))
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

import main  # noqa: E402
from kbsync.config import Settings  # noqa: E402


def test_limit_must_be_positive():
    with pytest.raises(SystemExit):
        main.parse_args(["--upload-all", "--limit", "0"])
    with pytest.raises(SystemExit):
        main.parse_args(["--upload-all", "--limit", "-3"])


def test_crash_still_writes_error_report(tmp_path, monkeypatch):
    def boom(settings):
        raise RuntimeError("network down")

    monkeypatch.setattr(main, "fetch_articles", boom)
    settings = Settings("k", "https://hc", "en-us", "kb", "articles", str(tmp_path), 400, 40, 2, "m")
    assert main.upload_all(settings, None) == 1
    data = json.loads((tmp_path / "last_run.json").read_text())
    assert data["status"] == "error" and "network down" in data["error"]
