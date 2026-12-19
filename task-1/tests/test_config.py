import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from kbsync import config  # noqa: E402


def load(monkeypatch, **env):
    monkeypatch.setattr(config, "load_dotenv", lambda: None)  # ignore any local .env
    for name in ("GEMINI_API_KEY", "API_KEY"):
        monkeypatch.delenv(name, raising=False)
    for name, value in env.items():
        monkeypatch.setenv(name, value)
    return config.load_settings()


def test_gemini_api_key_is_used(monkeypatch):
    assert load(monkeypatch, GEMINI_API_KEY="a", API_KEY="b").gemini_api_key == "a"


def test_api_key_is_the_fallback(monkeypatch):
    assert load(monkeypatch, API_KEY="b").gemini_api_key == "b"
    assert load(monkeypatch, GEMINI_API_KEY="", API_KEY="b").gemini_api_key == "b"


def test_no_key_means_missing(monkeypatch):
    assert not load(monkeypatch).has_api_key
