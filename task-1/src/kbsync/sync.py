"""Delta sync: upload new or changed articles, skip unchanged ones."""
from __future__ import annotations

import hashlib
import logging
from dataclasses import dataclass
from pathlib import Path
from typing import Protocol

from kbsync.markdown import filename, to_markdown
from kbsync.zendesk import Article

log = logging.getLogger(__name__)


class Store(Protocol):
    """What sync needs from a document store (real Gemini store or a fake)."""

    def list_documents(self) -> dict[str, tuple[str, str]]:
        """article_id -> (document name, content_hash)."""
        ...

    def upload(self, path: Path, article_id: str, content_hash: str, url: str) -> str:
        """Upload a file and return the new document name."""
        ...

    def delete(self, document_name: str) -> None: ...


@dataclass
class Counts:
    added: int = 0
    updated: int = 0
    skipped: int = 0


def content_hash(markdown: str) -> str:
    return hashlib.sha256(markdown.encode("utf-8")).hexdigest()


def sync(
    articles: list[Article],
    store: Store,
    out_dir: Path,
    base_url: str | None = None,
) -> Counts:
    """Bring the store in line with the articles.

    Markdown is written to out_dir (the upload needs a file on disk). Articles
    that disappeared from the help center are never deleted from the store.
    """
    counts = Counts()
    existing = store.list_documents()
    out_dir.mkdir(parents=True, exist_ok=True)
    for article in articles:
        article_id = str(article.id)
        markdown = to_markdown(article, base_url)
        new_hash = content_hash(markdown)
        old = existing.get(article_id)
        if old is not None and old[1] == new_hash:
            counts.skipped += 1
            continue
        path = out_dir / filename(article)
        path.write_text(markdown, encoding="utf-8")
        # Upload first, delete the old version after: a failed upload keeps the old one.
        store.upload(path, article_id, new_hash, article.html_url)
        if old is None:
            counts.added += 1
        else:
            store.delete(old[0])
            counts.updated += 1
    seen_ids = {str(a.id) for a in articles}
    gone = len(set(existing) - seen_ids)
    if gone:
        log.info("%d documents in the store no longer exist in the help center (kept)", gone)
    return counts
