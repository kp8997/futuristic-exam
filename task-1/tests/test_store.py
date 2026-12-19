import sys
from datetime import datetime, timezone
from pathlib import Path
from types import SimpleNamespace

import pytest
from google.genai import errors, types

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from kbsync.store import (  # noqa: E402
    DuplicateStoreError,
    GeminiStore,
    StoreError,
    find_store,
    get_or_create_store,
    with_retry,
)
from kbsync.sync import QuotaError  # noqa: E402


def rate_limit_error() -> errors.ClientError:
    return errors.ClientError(429, {"error": {"message": "quota", "status": "RESOURCE_EXHAUSTED"}})


def test_retry_waits_then_succeeds(caplog):
    calls = {"n": 0}
    waits: list[float] = []

    def flaky() -> str:
        calls["n"] += 1
        if calls["n"] < 3:
            raise rate_limit_error()
        return "ok"

    assert with_retry(flaky, "thing", waits.append) == "ok"
    assert waits == [2.0, 4.0]
    assert "429" in caplog.text


def test_persistent_429_becomes_quota_error():
    def always() -> None:
        raise rate_limit_error()

    with pytest.raises(QuotaError):
        with_retry(always, "thing", lambda _: None)


def test_server_retry_delay_is_honoured():
    body = {"error": {"message": "quota", "details": [
        {"@type": "type.googleapis.com/google.rpc.RetryInfo", "retryDelay": "13s"}]}}
    calls = {"n": 0}
    waits: list[float] = []

    def flaky() -> str:
        calls["n"] += 1
        if calls["n"] == 1:
            raise errors.ClientError(429, body)
        return "ok"

    assert with_retry(flaky, "thing", waits.append) == "ok"
    assert waits == [13.0]


def test_server_errors_are_retried_then_reraised_as_is():
    calls = {"n": 0}

    def down() -> None:
        calls["n"] += 1
        raise errors.ServerError(503, {"error": {"message": "unavailable", "status": "UNAVAILABLE"}})

    with pytest.raises(errors.ServerError):
        with_retry(down, "thing", lambda _: None)
    assert calls["n"] == 6


def test_network_errors_are_retried():
    calls = {"n": 0}

    def flaky() -> str:
        calls["n"] += 1
        if calls["n"] < 2:
            raise ConnectionError("reset")
        return "ok"

    assert with_retry(flaky, "thing", lambda _: None) == "ok"


def test_other_errors_are_not_retried():
    calls = {"n": 0}

    def bad() -> None:
        calls["n"] += 1
        raise errors.ClientError(400, {"error": {"message": "bad", "status": "INVALID"}})

    with pytest.raises(errors.ClientError):
        with_retry(bad, "thing", lambda _: None)
    assert calls["n"] == 1


def doc(name: str, article_id: str, content_hash: str, day: int) -> types.Document:
    return types.Document(
        name=name,
        create_time=datetime(2026, 1, day, tzinfo=timezone.utc),
        custom_metadata=[
            types.CustomMetadata(key="article_id", string_value=article_id),
            types.CustomMetadata(key="content_hash", string_value=content_hash),
        ],
    )


class FakeClient:
    """Just enough of genai.Client for GeminiStore."""

    def __init__(self, documents: list[types.Document]) -> None:
        self.uploads: list[dict] = []
        self.deleted: list[tuple[str, object]] = []
        self.polls = 0
        docs = documents
        outer = self

        class Documents:
            def list(self, parent: str, config=None):
                return iter(docs)

            def delete(self, name: str, config=None):
                outer.deleted.append((name, config))

        class Stores:
            documents = Documents()

            def upload_to_file_search_store(self, file_search_store_name, file, config):
                outer.uploads.append({"store": file_search_store_name, "file": file, "config": config})
                return SimpleNamespace(done=False)

        class Operations:
            def get(self, operation):
                outer.polls += 1
                response = SimpleNamespace(document_name="stores/s/documents/new")
                return SimpleNamespace(done=True, error=None, response=response)

        self.file_search_stores = Stores()
        self.operations = Operations()


def make_store(client: FakeClient) -> GeminiStore:
    return GeminiStore(client, "fileSearchStores/s", 400, 40, sleep=lambda _: None)


def test_scan_keeps_newest_duplicate_and_lists_older_as_stale(caplog):
    client = FakeClient([doc("d/a", "1", "h-old", 1), doc("d/b", "2", "h2", 2), doc("d/c", "1", "h-new", 3)])
    listing = make_store(client).scan()
    assert listing.current == {"1": ("d/c", "h-new"), "2": ("d/b", "h2")}
    assert listing.stale == ["d/a"]
    assert "2 documents" in caplog.text


def test_list_documents_asks_for_page_size_20():
    client = FakeClient([])
    seen = {}
    original = client.file_search_stores.documents.list

    def spy(parent, config=None):
        seen["config"] = config
        return original(parent)

    client.file_search_stores.documents.list = spy
    make_store(client).list_documents()
    assert seen["config"] == {"page_size": 20}


def test_upload_sends_metadata_and_chunking_and_waits(tmp_path):
    path = tmp_path / "1-a.md"
    path.write_text("hi")
    client = FakeClient([])
    name = make_store(client).upload(path, "1", "abc", "https://x/1")
    assert name == "stores/s/documents/new"
    assert client.polls == 1
    sent = client.uploads[0]
    assert sent["store"] == "fileSearchStores/s"
    metadata = {m.key: m.string_value for m in sent["config"].custom_metadata}
    assert metadata == {"article_id": "1", "content_hash": "abc", "url": "https://x/1"}
    chunking = sent["config"].chunking_config.white_space_config
    assert (chunking.max_tokens_per_chunk, chunking.max_overlap_tokens) == (400, 40)


def test_upload_raises_when_operation_has_error(tmp_path):
    path = tmp_path / "1-a.md"
    path.write_text("hi")
    client = FakeClient([])
    client.operations.get = lambda op: SimpleNamespace(done=True, error={"message": "nope"}, response=None)
    with pytest.raises(StoreError):
        make_store(client).upload(path, "1", "abc", "u")


def test_delete_uses_force():
    client = FakeClient([])
    make_store(client).delete("d/a")
    name, config = client.deleted[0]
    assert name == "d/a" and config.force is True


def test_upload_times_out_when_operation_never_finishes(tmp_path):
    path = tmp_path / "1-a.md"
    path.write_text("hi")
    client = FakeClient([])
    client.operations.get = lambda op: SimpleNamespace(done=False)
    now = {"t": 0.0}

    def sleep(seconds: float) -> None:
        now["t"] += seconds

    store = GeminiStore(client, "fileSearchStores/s", 400, 40, sleep=sleep, clock=lambda: now["t"])
    with pytest.raises(StoreError, match="timed out"):
        store.upload(path, "1", "abc", "u")
    assert 300 <= now["t"] < 310


def stores_client(*display_names: str) -> SimpleNamespace:
    stores = [SimpleNamespace(name=f"fileSearchStores/{i}", display_name=n)
              for i, n in enumerate(display_names)]
    created: list[str] = []

    def create(config):
        created.append(config["display_name"])
        return SimpleNamespace(name="fileSearchStores/new")

    fake = SimpleNamespace(list=lambda: iter(stores), create=create)
    return SimpleNamespace(file_search_stores=fake, created=created)


def test_find_store_returns_the_single_match():
    assert find_store(stores_client("other", "kb"), "kb") == "fileSearchStores/1"
    assert find_store(stores_client("other"), "kb") is None


def test_duplicate_store_names_stop_with_an_error(caplog):
    client = stores_client("kb", "kb")
    with pytest.raises(DuplicateStoreError):
        find_store(client, "kb")
    with pytest.raises(DuplicateStoreError):
        get_or_create_store(client, "kb")
    assert client.created == []
    assert "2 stores are named" in caplog.text


def test_extra_status_is_retried_only_when_asked():
    def not_found() -> None:
        raise errors.ClientError(404, {"error": {"message": "gone", "status": "NOT_FOUND"}})

    with pytest.raises(errors.ClientError):
        with_retry(not_found, "thing", lambda _: None)
    calls = {"n": 0}

    def flaky() -> str:
        calls["n"] += 1
        if calls["n"] < 3:
            not_found()
        return "ok"

    assert with_retry(flaky, "thing", lambda _: None, also=(404,)) == "ok"
