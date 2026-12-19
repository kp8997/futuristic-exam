"""Ask a question against the Gemini File Search store.

Usage: python ask.py "How do I add a YouTube video?"
"""
from __future__ import annotations

import argparse
import logging
import re
import sys
from dataclasses import dataclass
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "src"))

from google import genai  # noqa: E402
from google.genai import types  # noqa: E402

from kbsync.config import load_settings  # noqa: E402
from kbsync.store import StoreError, find_store, with_retry  # noqa: E402
from kbsync.sync import QuotaError  # noqa: E402

SYSTEM_PROMPT = """You are OptiBot, the customer-support bot for OptiSigns.com.
• Tone: helpful, factual, concise.
• Only answer using the uploaded docs.
• Max 5 bullet points; else link to the doc.
• Cite up to 3 "Article URL:" lines per reply."""

ARTICLE_URL = re.compile(r"Article URL:\s*(\S+)")


def cited_urls(answer: str) -> list[str]:
    """The distinct 'Article URL:' links in the answer, in order."""
    return list(dict.fromkeys(ARTICLE_URL.findall(answer)))


MAX_SOURCES = 3


@dataclass(frozen=True)
class RetrievedDoc:
    title: str
    url: str | None  # from the document's "url" custom metadata


def retrieved_docs(response: types.GenerateContentResponse) -> list[RetrievedDoc]:
    """The distinct documents File Search retrieved for this answer."""
    docs: list[RetrievedDoc] = []
    for candidate in response.candidates or []:
        metadata = candidate.grounding_metadata
        for chunk in (metadata.grounding_chunks if metadata else None) or []:
            context = chunk.retrieved_context
            if context is None or not context.title:
                continue
            url = next(
                (m.string_value for m in context.custom_metadata or [] if m.key == "url"),
                None,
            )
            doc = RetrievedDoc(context.title, url)
            if doc not in docs:
                docs.append(doc)
    return docs


def pick_sources(answer: str, docs: list[RetrievedDoc]) -> list[str]:
    """Up to 3 URLs, all of them from retrieved documents.

    Prefer the URLs the model wrote in the answer; if none of them was actually
    retrieved (or there are none), fall back to the retrieved documents' URLs.
    """
    retrieved = list(dict.fromkeys(d.url for d in docs if d.url))
    from_answer = [url for url in cited_urls(answer) if url in retrieved]
    return (from_answer or retrieved)[:MAX_SOURCES]


def empty_reason(response: types.GenerateContentResponse) -> str | None:
    """Why there is no answer text (blocked, cut off, or just empty); None if there is text."""
    if (response.text or "").strip():
        return None
    feedback = response.prompt_feedback
    if feedback and feedback.block_reason:
        return f"The question was blocked ({feedback.block_reason})."
    for candidate in response.candidates or []:
        if candidate.finish_reason and candidate.finish_reason.name != "STOP":
            return f"The answer was not produced (finish reason: {candidate.finish_reason.name})."
    return "The model returned an empty answer."


def ask(question: str) -> int:
    settings = load_settings()
    if not settings.has_api_key:
        print("GEMINI_API_KEY is missing.", file=sys.stderr)
        return 1
    client = genai.Client(api_key=settings.gemini_api_key)
    try:
        store_name = find_store(client, settings.store_display_name)
    except StoreError as exc:
        print(f"Cannot pick a store: {exc}", file=sys.stderr)
        return 1
    if store_name is None:
        print(f"Store {settings.store_display_name!r} not found. Run main.py --upload-all.",
              file=sys.stderr)
        return 1
    config = types.GenerateContentConfig(
        system_instruction=SYSTEM_PROMPT,
        tools=[types.Tool(file_search=types.FileSearch(file_search_store_names=[store_name]))],
    )
    try:
        response = with_retry(
            lambda: client.models.generate_content(
                model=settings.model, contents=question, config=config
            ),
            "generate_content",
        )
    except QuotaError as exc:
        print(f"Quota exhausted: {exc}", file=sys.stderr)
        return 1
    reason = empty_reason(response)
    if reason:
        print(reason, file=sys.stderr)
        return 1
    answer = response.text or ""
    docs = retrieved_docs(response)
    print(answer)
    print("\nCited sources:")
    for url in pick_sources(answer, docs):
        print(f"  {url}")
    print("\nRetrieved documents:")
    for doc in docs:
        print(f"  {doc.title}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Ask OptiBot a question.")
    parser.add_argument("question")
    logging.basicConfig(level=logging.WARNING)
    return ask(parser.parse_args().question)


if __name__ == "__main__":
    sys.exit(main())
