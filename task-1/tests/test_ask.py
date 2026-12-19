import sys
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).parent.parent))
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from ask import (  # noqa: E402
    SYSTEM_PROMPT,
    RetrievedDoc,
    cited_urls,
    empty_reason,
    pick_sources,
    retrieved_docs,
)


def chunk(title, url=None):
    metadata = [SimpleNamespace(key="url", string_value=url)] if url else []
    return SimpleNamespace(retrieved_context=SimpleNamespace(title=title, custom_metadata=metadata))


def response_with(chunks, text="hi", block=None, finish=None):
    metadata = SimpleNamespace(grounding_chunks=chunks)
    candidate = SimpleNamespace(grounding_metadata=metadata, finish_reason=finish)
    feedback = SimpleNamespace(block_reason=block) if block else None
    return SimpleNamespace(candidates=[candidate], text=text, prompt_feedback=feedback)


def test_cited_urls_are_distinct_and_ordered():
    answer = (
        "- step one\nArticle URL: https://hc/a-1\n"
        "- step two\nArticle URL: https://hc/b-2\nArticle URL: https://hc/a-1\n"
    )
    assert cited_urls(answer) == ["https://hc/a-1", "https://hc/b-2"]


def test_cited_urls_none():
    assert cited_urls("no sources here") == []


def test_retrieved_docs_have_title_and_url_and_no_repeats():
    response = response_with([chunk("a.md", "https://hc/a"), chunk("a.md", "https://hc/a"), chunk("b.md")])
    assert retrieved_docs(response) == [RetrievedDoc("a.md", "https://hc/a"), RetrievedDoc("b.md", None)]


def test_retrieved_docs_without_metadata():
    response = SimpleNamespace(candidates=[SimpleNamespace(grounding_metadata=None)])
    assert retrieved_docs(response) == []


DOCS = [RetrievedDoc(f"{n}.md", f"https://hc/{n}") for n in "abcde"]


def test_sources_prefer_urls_from_the_answer():
    answer = "Article URL: https://hc/c\nArticle URL: https://hc/a"
    assert pick_sources(answer, DOCS) == ["https://hc/c", "https://hc/a"]


def test_sources_drop_urls_that_were_not_retrieved():
    answer = "Article URL: https://invented/x\nArticle URL: https://hc/b"
    assert pick_sources(answer, DOCS) == ["https://hc/b"]


def test_sources_fall_back_to_retrieved_urls_capped_at_three():
    assert pick_sources("no url lines", DOCS) == ["https://hc/a", "https://hc/b", "https://hc/c"]
    assert pick_sources("Article URL: https://invented/x", DOCS) == [
        "https://hc/a", "https://hc/b", "https://hc/c"]


def test_sources_empty_when_nothing_retrieved():
    assert pick_sources("Article URL: https://invented/x", []) == []


def test_empty_reason_none_when_there_is_text():
    assert empty_reason(response_with([])) is None


def test_empty_reason_blocked_and_empty():
    assert "blocked" in empty_reason(response_with([], text="", block="SAFETY"))
    assert "empty" in empty_reason(response_with([], text=None))
    stopped = response_with([], text="", finish=SimpleNamespace(name="MAX_TOKENS"))
    assert "MAX_TOKENS" in empty_reason(stopped)


def test_system_prompt_mentions_article_url_rule():
    assert 'Cite up to 3 "Article URL:" lines per reply.' in SYSTEM_PROMPT
