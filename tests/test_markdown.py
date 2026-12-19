import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from kbsync.markdown import filename, slugify, to_markdown  # noqa: E402
from kbsync.zendesk import Article  # noqa: E402

BASE = "https://support.example.com"


def make(body: str, title: str = "Hello World", id: int = 42) -> Article:
    return Article(
        id=id,
        title=title,
        html_url=f"{BASE}/hc/en-us/articles/{id}",
        updated_at="2026-01-01T00:00:00Z",
        body=body,
    )


def test_header_has_title_and_url():
    md = to_markdown(make("<p>Hi</p>"), BASE)
    assert md.startswith("# Hello World\n\nArticle URL: https://support.example.com/hc/en-us/articles/42\n")
    assert md.endswith("Hi\n")


def test_headings_use_atx_and_lists_survive():
    md = to_markdown(make("<h2>Setup</h2><ul><li>One</li><li>Two</li></ul>"), BASE)
    assert "## Setup" in md
    assert "* One" in md and "* Two" in md


def test_code_block_is_fenced():
    md = to_markdown(make("<pre><code>print('x')</code></pre>"), BASE)
    assert "```" in md
    assert "print('x')" in md


def test_relative_link_becomes_absolute():
    md = to_markdown(make('<a href="/hc/en-us/articles/7-foo">Foo</a>'), BASE)
    assert "[Foo](https://support.example.com/hc/en-us/articles/7-foo)" in md


def test_iframe_becomes_plain_link():
    html = '<iframe src="//www.youtube.com/embed/abc" title="Demo"></iframe>'
    md = to_markdown(make(html), BASE)
    assert "<iframe" not in md
    assert "https://www.youtube.com/embed/abc" in md


def test_script_and_nav_are_removed():
    html = "<script>alert(1)</script><nav>Menu</nav><p>Keep me</p>"
    md = to_markdown(make(html), BASE)
    assert "alert" not in md and "Menu" not in md
    assert "Keep me" in md


def test_blank_lines_collapsed_and_single_trailing_newline():
    md = to_markdown(make("<p>A</p><p></p><p></p><p></p><p>B</p>"), BASE)
    assert "\n\n\n" not in md
    assert md.endswith("\n") and not md.endswith("\n\n")


def test_slugify_handles_accents_and_punctuation():
    assert slugify("Café Résumé: Setup & Go!") == "cafe-resume-setup-go"
    assert slugify("???") == "article"


def test_filename_format():
    assert filename(make("<p>x</p>", title="Hello, World!", id=7)) == "7-hello-world.md"


def test_in_page_anchor_is_left_alone():
    md = to_markdown(make('<a href="#setup">Setup</a>'), BASE)
    assert "[Setup](#setup)" in md


def test_one_cell_table_becomes_blockquote():
    html = "<table><tbody><tr><td><strong>NOTE:</strong> Be careful.</td></tr></tbody></table>"
    md = to_markdown(make(html), BASE)
    assert "> **NOTE:** Be careful." in md
    assert "|" not in md


def test_real_table_is_kept():
    html = "<table><tr><th>A</th><th>B</th></tr><tr><td>1</td><td>2</td></tr></table>"
    md = to_markdown(make(html), BASE)
    assert "| A | B |" in md


def test_headings_start_at_h2_and_do_not_skip_levels():
    html = "<h1>Intro</h1><h3>Deep</h3><h5>Deeper</h5><h3>Back</h3><h1>Next</h1>"
    md = to_markdown(make(html), BASE)
    lines = [line for line in md.splitlines() if line.startswith("#")]
    assert lines == ["# Hello World", "## Intro", "### Deep", "#### Deeper", "### Back", "## Next"]


def test_only_one_h1_when_body_starts_at_h3():
    md = to_markdown(make("<h3>First</h3><h2>Second</h2>"), BASE)
    assert sum(line.startswith("# ") for line in md.splitlines()) == 1
    assert "## First" in md and "## Second" in md


def test_multi_row_single_column_table_becomes_blockquote():
    html = "<table><tr><td><b>TIP</b></td></tr><tr><td>Use a playlist.</td></tr></table>"
    md = to_markdown(make(html), BASE)
    assert "> **TIP**" in md and "> Use a playlist." in md
    assert "| --- |" not in md


def test_table_without_th_uses_first_row_as_header():
    html = "<table><tr><td>Device</td><td>Path</td></tr><tr><td>USB</td><td>/mnt</td></tr></table>"
    md = to_markdown(make(html), BASE)
    assert "| Device | Path |\n| --- | --- |\n| USB | /mnt |" in md
    assert "|  |" not in md
