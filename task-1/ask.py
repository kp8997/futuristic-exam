"""Ask a question against the Gemini File Search store.

Usage: python ask.py "How do I add a YouTube video?"
"""
from __future__ import annotations

import argparse
import logging
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "src"))

from google import genai  # noqa: E402
from google.genai import types  # noqa: E402

from kbsync.config import load_settings  # noqa: E402
from kbsync.store import find_store, with_retry  # noqa: E402

SYSTEM_PROMPT = """You are OptiBot, the customer-support bot for OptiSigns.com.
• Tone: helpful, factual, concise.
• Only answer using the uploaded docs.
• Max 5 bullet points; else link to the doc.
• Cite up to 3 "Article URL:" lines per reply."""

ARTICLE_URL = re.compile(r"Article URL:\s*(\S+)")


def cited_urls(answer: str) -> list[str]:
    """The distinct 'Article URL:' links in the answer, in order."""
    return list(dict.fromkeys(ARTICLE_URL.findall(answer)))


def retrieved_titles(response: types.GenerateContentResponse) -> list[str]:
    """Titles of the documents File Search retrieved for this answer."""
    titles: list[str] = []
    for candidate in response.candidates or []:
        metadata = candidate.grounding_metadata
        for chunk in (metadata.grounding_chunks if metadata else None) or []:
            title = chunk.retrieved_context.title if chunk.retrieved_context else None
            if title and title not in titles:
                titles.append(title)
    return titles


def ask(question: str) -> int:
    settings = load_settings()
    if not settings.has_api_key:
        print("GEMINI_API_KEY is missing.", file=sys.stderr)
        return 1
    client = genai.Client(api_key=settings.gemini_api_key)
    store_name = find_store(client, settings.store_display_name)
    if store_name is None:
        print(f"Store {settings.store_display_name!r} not found. Run main.py --upload-all.",
              file=sys.stderr)
        return 1
    config = types.GenerateContentConfig(
        system_instruction=SYSTEM_PROMPT,
        tools=[types.Tool(file_search=types.FileSearch(file_search_store_names=[store_name]))],
    )
    response = with_retry(
        lambda: client.models.generate_content(
            model=settings.model, contents=question, config=config
        ),
        "generate_content",
    )
    answer = response.text or ""
    print(answer)
    print("\nCited sources:")
    for url in cited_urls(answer):
        print(f"  {url}")
    print("\nRetrieved documents:")
    for title in retrieved_titles(response):
        print(f"  {title}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Ask OptiBot a question.")
    parser.add_argument("question")
    logging.basicConfig(level=logging.WARNING)
    return ask(parser.parse_args().question)


if __name__ == "__main__":
    sys.exit(main())
