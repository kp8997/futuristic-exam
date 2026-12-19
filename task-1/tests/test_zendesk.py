import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from kbsync import zendesk  # noqa: E402
from kbsync.config import Settings  # noqa: E402

SETTINGS = Settings("", "https://hc.example.com", "en-us", "kb", "articles", "out", 400, 40, 2, "model")


class FakeResponse:
    def __init__(self, status: int, data: dict | None = None, headers: dict | None = None):
        self.status_code = status
        self.ok = status < 400
        self._data = data or {}
        self.headers = headers or {}

    def json(self) -> dict:
        return self._data


class FakeSession:
    def __init__(self, responses: list[FakeResponse]):
        self.responses = responses
        self.urls: list[str] = []

    def get(self, url: str, timeout: float) -> FakeResponse:
        self.urls.append(url)
        return self.responses.pop(0)


def item(id: int, body: str = "<p>x</p>", draft: bool = False) -> dict:
    return {"id": id, "title": f"T{id}", "html_url": f"https://hc.example.com/{id}",
            "updated_at": "2026-01-01T00:00:00Z", "body": body, "draft": draft}


def test_follows_next_page_and_skips_drafts_and_empty_bodies():
    session = FakeSession([
        FakeResponse(200, {"articles": [item(1), item(2, draft=True)], "next_page": "https://hc.example.com/page2"}),
        FakeResponse(200, {"articles": [item(3, body=" "), item(4)], "next_page": None}),
    ])
    articles = zendesk.fetch_articles(SETTINGS, session)
    assert [a.id for a in articles] == [1, 4]
    assert session.urls[1] == "https://hc.example.com/page2"


def test_retries_once_on_429_honouring_retry_after(monkeypatch):
    waits: list[float] = []
    monkeypatch.setattr(zendesk.time, "sleep", waits.append)
    session = FakeSession([
        FakeResponse(429, headers={"Retry-After": "3"}),
        FakeResponse(200, {"articles": [item(1), item(2)], "next_page": None}),
    ])
    assert len(zendesk.fetch_articles(SETTINGS, session)) == 2
    assert waits == [3.0]


def test_second_failure_raises(monkeypatch):
    monkeypatch.setattr(zendesk.time, "sleep", lambda s: None)
    session = FakeSession([FakeResponse(503), FakeResponse(503)])
    with pytest.raises(zendesk.ZendeskError):
        zendesk.fetch_articles(SETTINGS, session)


def test_too_few_articles_raises():
    session = FakeSession([FakeResponse(200, {"articles": [item(1)], "next_page": None})])
    with pytest.raises(zendesk.ZendeskError, match="at least 2"):
        zendesk.fetch_articles(SETTINGS, session)
