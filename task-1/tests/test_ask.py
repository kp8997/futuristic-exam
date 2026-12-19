import sys
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).parent.parent))
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from ask import SYSTEM_PROMPT, cited_urls, retrieved_titles  # noqa: E402


def test_cited_urls_are_distinct_and_ordered():
    answer = (
        "- step one\nArticle URL: https://hc/a-1\n"
        "- step two\nArticle URL: https://hc/b-2\nArticle URL: https://hc/a-1\n"
    )
    assert cited_urls(answer) == ["https://hc/a-1", "https://hc/b-2"]


def test_cited_urls_none():
    assert cited_urls("no sources here") == []


def test_retrieved_titles_from_grounding_chunks():
    def chunk(title):
        return SimpleNamespace(retrieved_context=SimpleNamespace(title=title))

    metadata = SimpleNamespace(grounding_chunks=[chunk("a.md"), chunk("a.md"), chunk("b.md")])
    response = SimpleNamespace(candidates=[SimpleNamespace(grounding_metadata=metadata)])
    assert retrieved_titles(response) == ["a.md", "b.md"]


def test_retrieved_titles_without_metadata():
    response = SimpleNamespace(candidates=[SimpleNamespace(grounding_metadata=None)])
    assert retrieved_titles(response) == []


def test_system_prompt_mentions_article_url_rule():
    assert 'Cite up to 3 "Article URL:" lines per reply.' in SYSTEM_PROMPT
