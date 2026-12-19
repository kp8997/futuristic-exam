"""Delta sync: upload new or changed articles, skip unchanged ones."""
from __future__ import annotations

import hashlib
import logging
import math
from dataclasses import dataclass, field
from pathlib import Path
from typing import Protocol

from kbsync.markdown import filename, to_markdown
from kbsync.zendesk import Article

log = logging.getLogger(__name__)


class QuotaError(Exception):
    """The API kept answering 429 (rate limit or quota) after all retries."""


@dataclass
class Listing:
    """What is in the store: the newest document per article, plus older copies."""

    current: dict[str, tuple[str, str]]  # article_id -> (document name, content_hash)
    stale: list[str]  # names of older duplicate documents


class Store(Protocol):
    """What sync needs from a document store (real Gemini store or a fake)."""

    def scan(self) -> Listing: ...

    def upload(self, path: Path, article_id: str, content_hash: str, url: str) -> str:
        """Upload a file and return the new document name."""
        ...

    def delete(self, document_name: str) -> None: ...


@dataclass
class Counts:
    added: int = 0
    updated: int = 0
    skipped: int = 0
    failed: int = 0
    failures: list[str] = field(default_factory=list)  # "article_id: error"
    duplicates_removed: int = 0
    chunks_estimate: int = 0
    aborted: str | None = None  # why the run stopped early, e.g. "quota exhausted"


def content_hash(markdown: str) -> str:
    return hashlib.sha256(markdown.encode("utf-8")).hexdigest()


CHARS_PER_TOKEN = 4
MAX_QUOTA_FAILURES = 5  # consecutive 429 failures before the run gives up


def estimate_chunks(markdown: str, chunk_tokens: int, chunk_overlap: int) -> int:
    """Rough chunk count: tokens (about 4 chars each) / (chunk size - overlap)."""
    tokens = len(markdown) / CHARS_PER_TOKEN
    return max(1, math.ceil(tokens / (chunk_tokens - chunk_overlap)))


def _sync_one(
    article: Article,
    existing: dict[str, tuple[str, str]],
    store: Store,
    out_dir: Path,
    base_url: str | None,
    counts: Counts,
    chunk_size: tuple[int, int],
) -> None:
    article_id = str(article.id)
    markdown = to_markdown(article, base_url)
    new_hash = content_hash(markdown)
    old = existing.get(article_id)
    if old is not None and old[1] == new_hash:
        counts.skipped += 1
        return
    path = out_dir / filename(article)
    path.write_text(markdown, encoding="utf-8")
    # Upload first, delete the old version after: a failed upload keeps the old one.
    store.upload(path, article_id, new_hash, article.html_url)
    counts.chunks_estimate += estimate_chunks(markdown, *chunk_size)
    if old is None:
        counts.added += 1
    else:
        store.delete(old[0])
        counts.updated += 1


def _delete_stale(stale: list[str], store: Store, counts: Counts) -> None:
    """Delete older duplicate documents; the newest copy stays."""
    for name in stale:
        try:
            store.delete(name)
            counts.duplicates_removed += 1
            log.info("Deleted older duplicate document %s", name)
        except Exception as exc:
            counts.failed += 1
            counts.failures.append(f"duplicate {name}: {exc}")
            log.error("Could not delete duplicate %s: %s", name, exc)


def sync(
    articles: list[Article],
    store: Store,
    out_dir: Path,
    base_url: str | None = None,
    chunk_size: tuple[int, int] = (400, 40),
) -> Counts:
    """Bring the store in line with the articles.

    Markdown is written to out_dir (the upload needs a file on disk). Articles
    that disappeared from the help center are never deleted from the store.
    A failure on one article is recorded in the counts and the run continues,
    except after MAX_QUOTA_FAILURES quota failures in a row, which stops the run.
    """
    counts = Counts()
    listing = store.scan()
    existing = listing.current
    _delete_stale(listing.stale, store, counts)
    out_dir.mkdir(parents=True, exist_ok=True)
    quota_streak = 0
    for article in articles:
        try:
            _sync_one(article, existing, store, out_dir, base_url, counts, chunk_size)
            quota_streak = 0
        except Exception as exc:  # one bad article must not stop the run
            counts.failed += 1
            counts.failures.append(f"{article.id}: {exc}")
            log.error("Article %s failed: %s", article.id, exc)
            quota_streak = quota_streak + 1 if isinstance(exc, QuotaError) else 0
            if quota_streak >= MAX_QUOTA_FAILURES:
                counts.aborted = "quota exhausted"
                log.error("quota exhausted: %d articles in a row failed with 429, stopping",
                          quota_streak)
                break
    seen_ids = {str(a.id) for a in articles}
    gone = len(set(existing) - seen_ids)
    if gone:
        log.info("%d documents in the store no longer exist in the help center (kept)", gone)
    return counts
