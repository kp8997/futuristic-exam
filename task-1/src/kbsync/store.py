"""Gemini File Search store operations."""
from __future__ import annotations

import logging
import re
import time
from collections.abc import Callable
from datetime import datetime, timezone
from pathlib import Path
from typing import TypeVar

import httpx2
from google import genai
from google.genai import errors, types

from kbsync.sync import Listing, QuotaError

log = logging.getLogger(__name__)

T = TypeVar("T")

MAX_ATTEMPTS = 6
PAGE_SIZE = 20
BASE_DELAY_S = 2.0
POLL_INTERVAL_S = 2.0
UPLOAD_TIMEOUT_S = 300.0  # per file, for the whole upload operation
FORCE_DELETE = types.DeleteDocumentConfig(force=True)


class StoreError(Exception):
    """An upload operation finished with an error, or the store is unusable."""


class DuplicateStoreError(StoreError):
    """More than one store has the configured display name."""


MAX_SERVER_DELAY_S = 120.0
DELAY_PATTERN = re.compile(r"(\d+(?:\.\d+)?)s")
NETWORK_ERRORS = (ConnectionError, TimeoutError, httpx2.TransportError)


def retry_reason(exc: Exception, also: tuple[int, ...] = ()) -> str | None:
    """Why this error is worth retrying (429, 5xx, network, or a code in `also`), or None."""
    if isinstance(exc, errors.APIError):
        if exc.code == 429:
            return "429 rate limited"
        if exc.code >= 500:
            return f"{exc.code} server error"
        if exc.code in also:
            return f"{exc.code} transient error"
        return None
    if isinstance(exc, NETWORK_ERRORS):
        return f"network error ({type(exc).__name__})"
    return None


def server_delay(exc: Exception) -> float | None:
    """The retryDelay the server put in the error body (e.g. "13s"), if any."""
    details = getattr(exc, "details", None)
    body = details.get("error", details) if isinstance(details, dict) else {}
    for item in body.get("details") or []:
        match = DELAY_PATTERN.fullmatch(str(item.get("retryDelay", ""))) if isinstance(item, dict) else None
        if match:
            return float(match.group(1))
    return None


def with_retry(
    call: Callable[[], T],
    what: str,
    sleep: Callable[[float], None] = time.sleep,
    also: tuple[int, ...] = (),
) -> T:
    """Run call(); on 429, 5xx, a network error or a status in `also`, wait and try again.

    The wait is the server's retryDelay when it gives one, else 2s, 4s, 8s...
    A 429 that never clears raises QuotaError; other errors are re-raised as is.
    """
    for attempt in range(1, MAX_ATTEMPTS + 1):
        try:
            return call()
        except Exception as exc:
            reason = retry_reason(exc, also)
            if reason is None:
                raise
            if attempt == MAX_ATTEMPTS:
                if reason.startswith("429"):
                    raise QuotaError(f"{what}: still {reason} after {attempt} attempts") from exc
                raise
            delay = server_delay(exc) or BASE_DELAY_S * 2 ** (attempt - 1)
            delay = min(delay, MAX_SERVER_DELAY_S)
            log.warning("%s on %s, retry %d in %.0fs", reason, what, attempt, delay)
            sleep(delay)
    raise AssertionError("unreachable")


def find_store(client: genai.Client, display_name: str) -> str | None:
    """Return the resource name of the store with this display name, if any.

    More than one match is an error: we cannot know which one is the right one.
    """
    stores = with_retry(lambda: list(client.file_search_stores.list()), "list stores")
    names = [store.name for store in stores if store.display_name == display_name]
    if len(names) > 1:
        message = f"{len(names)} stores are named {display_name!r}: {', '.join(names)}"
        log.error(message)
        raise DuplicateStoreError(message)
    return names[0] if names else None


def get_or_create_store(client: genai.Client, display_name: str) -> str:
    name = find_store(client, display_name)
    if name:
        log.info("Reusing store %s (%s)", display_name, name)
        return name
    store = with_retry(
        lambda: client.file_search_stores.create(config={"display_name": display_name}),
        "create store",
    )
    log.info("Created store %s (%s)", display_name, store.name)
    return store.name


EPOCH = datetime.min.replace(tzinfo=timezone.utc)


def _created(document: types.Document) -> datetime:
    return document.create_time or EPOCH


def _metadata_value(document: types.Document, key: str) -> str | None:
    for item in document.custom_metadata or []:
        if item.key == key:
            return item.string_value
    return None


class GeminiStore:
    """Implements the Store protocol from sync.py on top of a File Search store."""

    def __init__(
        self,
        client: genai.Client,
        store_name: str,
        chunk_tokens: int,
        chunk_overlap: int,
        sleep: Callable[[float], None] = time.sleep,
        clock: Callable[[], float] = time.monotonic,
    ) -> None:
        self.client = client
        self.store_name = store_name
        self.chunk_tokens = chunk_tokens
        self.chunk_overlap = chunk_overlap
        self.sleep = sleep
        self.clock = clock

    def _retry(self, call: Callable[[], T], what: str, also: tuple[int, ...] = ()) -> T:
        return with_retry(call, what, self.sleep, also)

    def upload(self, path: Path, article_id: str, content_hash: str, url: str) -> str:
        config = types.UploadToFileSearchStoreConfig(
            display_name=path.name,
            mime_type="text/markdown",
            custom_metadata=[
                types.CustomMetadata(key="article_id", string_value=article_id),
                types.CustomMetadata(key="content_hash", string_value=content_hash),
                types.CustomMetadata(key="url", string_value=url),
            ],
            chunking_config=types.ChunkingConfig(
                white_space_config=types.WhiteSpaceConfig(
                    max_tokens_per_chunk=self.chunk_tokens,
                    max_overlap_tokens=self.chunk_overlap,
                )
            ),
        )
        operation = self._retry(
            lambda: self.client.file_search_stores.upload_to_file_search_store(
                file_search_store_name=self.store_name, file=path, config=config
            ),
            f"upload {path.name}",
            also=(404,),  # the final step of a resumable upload sometimes 404s, then works
        )
        deadline = self.clock() + UPLOAD_TIMEOUT_S
        while not operation.done:
            if self.clock() >= deadline:
                raise StoreError(f"upload of {path.name} timed out after {UPLOAD_TIMEOUT_S:.0f}s")
            self.sleep(POLL_INTERVAL_S)
            current = operation
            operation = self._retry(
                lambda: self.client.operations.get(current), f"poll {path.name}"
            )
        if operation.error:
            raise StoreError(f"upload of {path.name} failed: {operation.error}")
        return operation.response.document_name

    def scan(self) -> Listing:
        """The newest document per article; older copies of an article are 'stale'."""
        documents = self._retry(
            lambda: list(
                self.client.file_search_stores.documents.list(
                    parent=self.store_name, config={"page_size": PAGE_SIZE}
                )
            ),
            "list documents",
        )
        by_article: dict[str, list[types.Document]] = {}
        for doc in documents:
            article_id = _metadata_value(doc, "article_id")
            if article_id is None:
                log.warning("Document %s has no article_id metadata, ignored", doc.name)
                continue
            by_article.setdefault(article_id, []).append(doc)
        current: dict[str, tuple[str, str]] = {}
        stale: list[str] = []
        for article_id, docs in by_article.items():
            docs.sort(key=_created)  # oldest first, newest last
            newest = docs[-1]
            current[article_id] = (newest.name, _metadata_value(newest, "content_hash") or "")
            if len(docs) > 1:
                log.warning("Article %s has %d documents; keeping the newest %s",
                            article_id, len(docs), newest.name)
                stale.extend(doc.name for doc in docs[:-1])
        return Listing(current, stale)

    def list_documents(self) -> dict[str, tuple[str, str]]:
        """article_id -> (document name, content_hash)."""
        return self.scan().current

    def delete(self, document_name: str) -> None:
        self._retry(
            lambda: self.client.file_search_stores.documents.delete(
                name=document_name, config=FORCE_DELETE
            ),
            f"delete {document_name}",
        )
