"""Gemini File Search store operations."""
from __future__ import annotations

import logging
import time
from collections.abc import Callable
from datetime import datetime, timezone
from pathlib import Path
from typing import TypeVar

from google import genai
from google.genai import errors, types

log = logging.getLogger(__name__)

T = TypeVar("T")

MAX_ATTEMPTS = 6
BASE_DELAY_S = 2.0
POLL_INTERVAL_S = 2.0
FORCE_DELETE = types.DeleteDocumentConfig(force=True)


class StoreError(Exception):
    """An upload operation finished with an error."""


def with_retry(
    call: Callable[[], T],
    what: str,
    sleep: Callable[[float], None] = time.sleep,
) -> T:
    """Run call(); on HTTP 429 wait 2s, 4s, 8s... and try again, then give up."""
    for attempt in range(1, MAX_ATTEMPTS + 1):
        try:
            return call()
        except errors.ClientError as exc:
            if exc.code != 429 or attempt == MAX_ATTEMPTS:
                raise
            delay = BASE_DELAY_S * 2 ** (attempt - 1)
            log.warning("429 rate limited on %s, retry %d in %.0fs", what, attempt, delay)
            sleep(delay)
    raise AssertionError("unreachable")


def find_store(client: genai.Client, display_name: str) -> str | None:
    """Return the resource name of the store with this display name, if any."""
    for store in with_retry(lambda: list(client.file_search_stores.list()), "list stores"):
        if store.display_name == display_name:
            return store.name
    return None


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
    ) -> None:
        self.client = client
        self.store_name = store_name
        self.chunk_tokens = chunk_tokens
        self.chunk_overlap = chunk_overlap
        self.sleep = sleep

    def _retry(self, call: Callable[[], T], what: str) -> T:
        return with_retry(call, what, self.sleep)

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
        )
        while not operation.done:
            self.sleep(POLL_INTERVAL_S)
            current = operation
            operation = self._retry(
                lambda: self.client.operations.get(current), f"poll {path.name}"
            )
        if operation.error:
            raise StoreError(f"upload of {path.name} failed: {operation.error}")
        return operation.response.document_name

    def list_documents(self) -> dict[str, tuple[str, str]]:
        """article_id -> (document name, content_hash). Newest wins on duplicates."""
        documents = self._retry(
            lambda: list(
                self.client.file_search_stores.documents.list(parent=self.store_name)
            ),
            "list documents",
        )
        found: dict[str, types.Document] = {}
        for doc in documents:
            article_id = _metadata_value(doc, "article_id")
            if article_id is None:
                log.warning("Document %s has no article_id metadata, ignored", doc.name)
                continue
            if article_id in found:
                log.warning("Duplicate documents for article %s: %s and %s",
                            article_id, found[article_id].name, doc.name)
                if _created(doc) <= _created(found[article_id]):
                    continue
            found[article_id] = doc
        return {
            article_id: (doc.name, _metadata_value(doc, "content_hash") or "")
            for article_id, doc in found.items()
        }

    def delete(self, document_name: str) -> None:
        self._retry(
            lambda: self.client.file_search_stores.documents.delete(
                name=document_name, config=FORCE_DELETE
            ),
            f"delete {document_name}",
        )
