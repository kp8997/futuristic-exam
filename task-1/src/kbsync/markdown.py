"""Convert article HTML to clean Markdown."""
from __future__ import annotations

import re
import unicodedata
from urllib.parse import urljoin

from bs4 import BeautifulSoup
from markdownify import markdownify

from kbsync.zendesk import Article

REMOVE_TAGS = ["script", "style", "noscript", "nav", "header", "footer", "aside"]
NAV_CLASS_PATTERN = re.compile(r"breadcrumb|navigation|navbar|sidebar", re.I)
MAX_SLUG_LENGTH = 60


def _remove_noise(soup: BeautifulSoup) -> None:
    for tag in soup.find_all(REMOVE_TAGS):
        tag.decompose()
    for tag in soup.find_all(class_=NAV_CLASS_PATTERN):
        tag.decompose()


def _absolutize_links(soup: BeautifulSoup, base_url: str) -> None:
    for tag in soup.find_all("a", href=True):
        if tag["href"].startswith("#"):
            continue  # in-page anchor: keep as is, joining would drop the article path
        tag["href"] = urljoin(base_url, tag["href"])
    for tag in soup.find_all("img", src=True):
        tag["src"] = urljoin(base_url, tag["src"])


def _iframes_to_links(soup: BeautifulSoup, base_url: str) -> None:
    """Replace each iframe with a paragraph holding a plain link to its source."""
    for frame in soup.find_all("iframe"):
        src = frame.get("src")
        if not src:
            frame.decompose()
            continue
        url = urljoin(base_url, src)
        label = frame.get("title") or "Embedded video"
        link = soup.new_tag("a", href=url)
        link.string = f"{label}: {url}"
        paragraph = soup.new_tag("p")
        paragraph.append(link)
        frame.replace_with(paragraph)


def _normalise_headings(soup: BeautifulSoup) -> None:
    """Make article headings start at h2 and never skip a level.

    The title is the only h1 (added in the header). Each heading becomes one
    level below its nearest earlier heading of a smaller original level.
    """
    stack: list[tuple[int, int]] = []  # (original level, new level)
    for tag in soup.find_all(re.compile(r"^h[1-6]$")):
        original = int(tag.name[1])
        while stack and stack[-1][0] >= original:
            stack.pop()
        new = min(stack[-1][1] + 1, 6) if stack else 2
        stack.append((original, new))
        tag.name = f"h{new}"


def _callouts_to_blockquotes(soup: BeautifulSoup) -> None:
    """Zendesk callout boxes are single-column tables; turn them into blockquotes.

    Each row (for example "NOTE" then the text) becomes its own paragraph.
    """
    for table in soup.find_all("table"):
        rows = table.find_all("tr")
        row_cells = [row.find_all(["td", "th"]) for row in rows]
        if not rows or any(len(cells) != 1 for cells in row_cells):
            continue
        quote = soup.new_tag("blockquote")
        for (cell,) in row_cells:
            div = soup.new_tag("div")
            div.extend(list(cell.contents))
            quote.append(div)
        table.replace_with(quote)


def _promote_first_row_to_header(soup: BeautifulSoup) -> None:
    """Tables with no <th> would get an empty Markdown header row; use row 1 instead."""
    for table in soup.find_all("table"):
        if table.find("th"):
            continue
        first_row = table.find("tr")
        if first_row is None:
            continue
        for cell in first_row.find_all("td"):
            cell.name = "th"


def _collapse_blank_lines(text: str) -> str:
    text = re.sub(r"[ \t]+\n", "\n", text)
    return re.sub(r"\n{3,}", "\n\n", text).strip()


def to_markdown(article: Article, base_url: str | None = None) -> str:
    """Header (title + URL) followed by the cleaned article body.

    base_url is used to make relative links absolute. It falls back to the
    article's own URL, which has the same origin.
    """
    base = base_url or article.html_url
    soup = BeautifulSoup(article.body, "html.parser")
    _remove_noise(soup)
    _iframes_to_links(soup, base)
    _callouts_to_blockquotes(soup)
    _promote_first_row_to_header(soup)
    _normalise_headings(soup)
    _absolutize_links(soup, base)
    body = markdownify(str(soup), heading_style="ATX")
    header = f"# {article.title}\n\nArticle URL: {article.html_url}"
    return _collapse_blank_lines(f"{header}\n\n{body}") + "\n"


def slugify(title: str) -> str:
    """Lowercase ASCII slug: accents stripped, punctuation turned into dashes."""
    ascii_text = (
        unicodedata.normalize("NFKD", title).encode("ascii", "ignore").decode("ascii")
    )
    slug = re.sub(r"[^a-z0-9]+", "-", ascii_text.lower()).strip("-")
    return slug[:MAX_SLUG_LENGTH].strip("-") or "article"


def filename(article: Article) -> str:
    return f"{article.id}-{slugify(article.title)}.md"
