import sys
from dataclasses import replace
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from kbsync.sync import Counts, sync  # noqa: E402
from kbsync.zendesk import Article  # noqa: E402


class FakeStore:
    """In-memory stand-in for the Gemini store."""

    def __init__(self) -> None:
        self.docs: dict[str, tuple[str, str]] = {}  # article_id -> (name, hash)
        self.deleted: list[str] = []
        self._n = 0

    def list_documents(self) -> dict[str, tuple[str, str]]:
        return dict(self.docs)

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
    assert counts == Counts(added=3, updated=0, skipped=0)
    assert len(store.docs) == 3
    assert (tmp_path / "1-title-1.md").exists()


def test_second_run_skips_unchanged(tmp_path):
    store = FakeStore()
    articles = [make(1), make(2)]
    sync(articles, store, tmp_path)
    counts = sync(articles, store, tmp_path)
    assert counts == Counts(added=0, updated=0, skipped=2)
    assert store.deleted == []


def test_edited_article_is_updated_and_old_document_deleted(tmp_path):
    store = FakeStore()
    articles = [make(1), make(2)]
    sync(articles, store, tmp_path)
    old_name = store.docs["2"][0]
    articles[1] = replace(articles[1], body="<p>changed</p>")
    counts = sync(articles, store, tmp_path)
    assert counts == Counts(added=0, updated=1, skipped=1)
    assert store.deleted == [old_name]
    assert store.docs["2"][0] != old_name


def test_missing_articles_are_not_deleted(tmp_path):
    store = FakeStore()
    sync([make(1), make(2)], store, tmp_path)
    counts = sync([make(1)], store, tmp_path)
    assert counts == Counts(added=0, updated=0, skipped=1)
    assert store.deleted == []
    assert "2" in store.docs
