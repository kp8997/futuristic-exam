import sys
from dataclasses import replace
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from kbsync.sync import Listing, QuotaError, estimate_chunks, sync  # noqa: E402
from kbsync.zendesk import Article  # noqa: E402


class FakeStore:
    """In-memory stand-in for the Gemini store."""

    def __init__(self) -> None:
        self.docs: dict[str, tuple[str, str]] = {}  # article_id -> (name, hash)
        self.deleted: list[str] = []
        self.stale: list[str] = []  # older duplicate documents to report
        self._n = 0

    def scan(self) -> Listing:
        return Listing(dict(self.docs), list(self.stale))

    def upload(self, path: Path, article_id: str, content_hash: str, url: str) -> str:
        self._n += 1
        name = f"docs/{self._n}"
        self.docs[article_id] = (name, content_hash)
        return name

    def delete(self, document_name: str) -> None:
        self.deleted.append(document_name)


def make(id: int, body: str = "<p>x</p>") -> Article:
    return Article(id, f"Title {id}", f"https://hc.example.com/{id}", "2026-01-01T00:00:00Z", body)


def test_first_run_adds_all(tmp_path):
    store = FakeStore()
    counts = sync([make(1), make(2), make(3)], store, tmp_path)
    assert (counts.added, counts.updated, counts.skipped) == (3, 0, 0)
    assert len(store.docs) == 3
    assert (tmp_path / "1-title-1.md").exists()


def test_second_run_skips_unchanged(tmp_path):
    store = FakeStore()
    articles = [make(1), make(2)]
    sync(articles, store, tmp_path)
    counts = sync(articles, store, tmp_path)
    assert (counts.added, counts.updated, counts.skipped) == (0, 0, 2)
    assert store.deleted == []


def test_edited_article_is_updated_and_old_document_deleted(tmp_path):
    store = FakeStore()
    articles = [make(1), make(2)]
    sync(articles, store, tmp_path)
    old_name = store.docs["2"][0]
    articles[1] = replace(articles[1], body="<p>changed</p>")
    counts = sync(articles, store, tmp_path)
    assert (counts.added, counts.updated, counts.skipped) == (0, 1, 1)
    assert store.deleted == [old_name]
    assert store.docs["2"][0] != old_name


def test_missing_articles_are_not_deleted(tmp_path):
    store = FakeStore()
    sync([make(1), make(2)], store, tmp_path)
    counts = sync([make(1)], store, tmp_path)
    assert (counts.added, counts.updated, counts.skipped) == (0, 0, 1)
    assert store.deleted == []
    assert "2" in store.docs


class FlakyStore(FakeStore):
    """Fails the upload of one article id."""

    def __init__(self, bad_id: str) -> None:
        super().__init__()
        self.bad_id = bad_id

    def upload(self, path: Path, article_id: str, content_hash: str, url: str) -> str:
        if article_id == self.bad_id:
            raise RuntimeError("upload failed")
        return super().upload(path, article_id, content_hash, url)


def test_failed_article_is_recorded_and_run_continues(tmp_path):
    store = FlakyStore(bad_id="2")
    counts = sync([make(1), make(2), make(3)], store, tmp_path)
    assert (counts.added, counts.failed) == (2, 1)
    assert counts.failures == ["2: upload failed"]
    assert set(store.docs) == {"1", "3"}


def test_failed_update_keeps_old_document(tmp_path):
    store = FakeStore()
    sync([make(2)], store, tmp_path)
    old = store.docs["2"]
    flaky = FlakyStore(bad_id="2")
    flaky.docs = dict(store.docs)
    counts = sync([make(2, "<p>changed</p>")], flaky, tmp_path)
    assert counts.failed == 1 and counts.updated == 0
    assert flaky.deleted == [] and flaky.docs["2"] == old


def test_estimate_chunks():
    assert estimate_chunks("x" * 3600, 400, 40) == 3  # 900 tokens / 360
    assert estimate_chunks("", 400, 40) == 1


class QuotaStore(FakeStore):
    """Raises QuotaError for every upload."""

    def upload(self, path: Path, article_id: str, content_hash: str, url: str) -> str:
        raise QuotaError("429")


def test_five_quota_failures_in_a_row_stop_the_run(tmp_path, caplog):
    store = QuotaStore()
    counts = sync([make(i) for i in range(1, 11)], store, tmp_path)
    assert counts.failed == 5
    assert counts.aborted == "quota exhausted"
    assert "quota exhausted" in caplog.text


def test_quota_streak_is_reset_by_a_success(tmp_path):
    class Alternating(FakeStore):
        def upload(self, path, article_id, content_hash, url):
            if int(article_id) % 2:
                raise QuotaError("429")
            return super().upload(path, article_id, content_hash, url)

    counts = sync([make(i) for i in range(1, 13)], Alternating(), tmp_path)
    assert counts.aborted is None and counts.failed == 6 and counts.added == 6


def test_older_duplicates_are_deleted_and_counted(tmp_path):
    store = FakeStore()
    articles = [make(1), make(2)]
    sync(articles, store, tmp_path)
    store.stale = ["docs/old-1", "docs/old-2"]
    counts = sync(articles, store, tmp_path)
    assert counts.duplicates_removed == 2 and counts.skipped == 2
    assert store.deleted == ["docs/old-1", "docs/old-2"]


def test_failed_duplicate_delete_is_a_failure_not_a_crash(tmp_path):
    class Broken(FakeStore):
        def delete(self, document_name: str) -> None:
            raise RuntimeError("nope")

    store = Broken()
    store.stale = ["docs/old"]
    counts = sync([make(1)], store, tmp_path)
    assert counts.failed == 1 and counts.duplicates_removed == 0 and counts.added == 1
