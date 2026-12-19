"""Fetch articles from the Zendesk Help Center API."""
from __future__ import annotations

import logging
import time
from dataclasses import dataclass

import requests

from kbsync.config import Settings

log = logging.getLogger(__name__)

TIMEOUT_SECONDS = 30
MAX_RETRY_WAIT_SECONDS = 60
DEFAULT_RETRY_WAIT_SECONDS = 5
RETRY_STATUSES = {429, 500, 502, 503, 504}


class ZendeskError(RuntimeError):
    """Raised when the help center cannot be read or returns too little."""


@dataclass(frozen=True)
class Article:
    id: int
    title: str
    html_url: str
    updated_at: str
    body: str  # HTML


def _retry_wait(response: requests.Response) -> float:
    """Seconds to wait before the retry, from Retry-After if it is a number."""
    header = response.headers.get("Retry-After", "")
    try:
        wait = float(header)
    except ValueError:
        wait = DEFAULT_RETRY_WAIT_SECONDS
    return max(0.0, min(wait, MAX_RETRY_WAIT_SECONDS))


def _get_json(session: requests.Session, url: str) -> dict:
    """GET a URL and parse JSON. Retries once on 429/5xx."""
    for attempt in (1, 2):
        try:
            response = session.get(url, timeout=TIMEOUT_SECONDS)
        except requests.RequestException as exc:
            raise ZendeskError(f"Request failed for {url}: {exc}") from exc
        if response.status_code in RETRY_STATUSES and attempt == 1:
            wait = _retry_wait(response)
            log.warning("HTTP %s from %s, retrying in %.0fs", response.status_code, url, wait)
            time.sleep(wait)
            continue
        if not response.ok:
            raise ZendeskError(f"HTTP {response.status_code} for {url}")
        return response.json()
    raise ZendeskError(f"Unreachable retry state for {url}")  # pragma: no cover


def _to_article(item: dict) -> Article | None:
    """Build an Article, or None for drafts and articles with no body."""
    body = item.get("body") or ""
    if item.get("draft") or not body.strip():
        return None
    return Article(
        id=item["id"],
        title=item.get("title") or "",
        html_url=item["html_url"],
        updated_at=item["updated_at"],
        body=body,
    )


def fetch_articles(settings: Settings, session: requests.Session | None = None) -> list[Article]:
    """Fetch every published article, following next_page until it is null."""
    session = session or requests.Session()
    base = settings.help_center_url.rstrip("/")
    url: str | None = (
        f"{base}/api/v2/help_center/{settings.locale}/articles.json?per_page=100"
    )
    articles: list[Article] = []
    while url:
        data = _get_json(session, url)
        for item in data.get("articles", []):
            article = _to_article(item)
            if article is not None:
                articles.append(article)
        url = data.get("next_page")
        log.info("Fetched %d usable articles so far", len(articles))
    if len(articles) < settings.min_articles:
        raise ZendeskError(
            f"Only {len(articles)} articles fetched, expected at least "
            f"{settings.min_articles} (MIN_ARTICLES)."
        )
    return articles
