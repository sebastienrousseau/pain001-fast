#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Build the static HTML user manual and stamp rustdoc pages with author link."""

from __future__ import annotations

import html
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
RUSTDOC = ROOT / "target" / "doc"
PROJECT = "pain001-fast"
AUTHOR_FOOTER = (
    '© 2026 <a href="https://sebastienrousseau.com/" '
    'rel="author">Sebastien Rousseau</a>'
)
LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")
CODE_SPAN_RE = re.compile(r"`([^`]+)`")
HEADING_TAGS = {"# ": "h1", "## ": "h2", "### ": "h3"}


def _inline(text: str) -> str:
    escaped = html.escape(text, quote=False)
    with_code = CODE_SPAN_RE.sub(r"<code>\1</code>", escaped)
    return LINK_RE.sub(
        lambda m: f'<a href="{html.escape(m[2], quote=True)}">{m[1]}</a>',
        with_code,
    )


def _format_block_line(raw: str) -> str:
    if raw.startswith("<!--") or not raw.strip():
        return ""
    for prefix, tag in HEADING_TAGS.items():
        if raw.startswith(prefix):
            return f"<{tag}>{_inline(raw[len(prefix) :].strip())}</{tag}>"
    if raw.startswith(("- ", "* ")):
        return f"<p>&bull; {_inline(raw[2:].strip())}</p>"
    return f"<p>{_inline(raw.strip())}</p>"


def render_markdown(source: str) -> str:
    """Convert Markdown headings, bullets and code fences to HTML5."""
    out: list[str] = []
    in_code = False
    for raw in source.splitlines():
        if raw.startswith("```"):
            out.append("</code></pre>" if in_code else "<pre><code>")
            in_code = not in_code
        elif in_code:
            out.append(html.escape(raw))
        else:
            block = _format_block_line(raw)
            if block:
                out.append(block)
    return "\n".join(out)


def _page(title: str, body: str, nav: list[tuple[str, str]]) -> str:
    links = " | ".join(
        f'<a href="{html.escape(href, quote=True)}">{html.escape(label)}</a>'
        for label, href in nav
    )
    safe_title = html.escape(f"{title} - {PROJECT}")
    return (
        "<!DOCTYPE html>\n"
        '<html lang="en">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" '
        'content="width=device-width, initial-scale=1">\n'
        f"<title>{safe_title}</title>\n</head>\n<body>\n"
        f"<nav>{links}</nav>\n<main>\n{body}\n</main>\n"
        f"<footer>{AUTHOR_FOOTER} &middot; {PROJECT}</footer>\n"
        "</body>\n</html>\n"
    )


def _copy_and_stamp_rustdoc(rustdoc_dir: Path, dest_dir: Path) -> None:
    if not rustdoc_dir.is_dir():
        return
    if dest_dir.exists():
        shutil.rmtree(dest_dir)
    shutil.copytree(rustdoc_dir, dest_dir)
    footer_tag = f"<footer>{AUTHOR_FOOTER}</footer>"
    for html_path in sorted(dest_dir.rglob("*.html")):
        text = html_path.read_text(encoding="utf-8")
        if AUTHOR_FOOTER in text:
            continue
        if "</body>" in text:
            stamped = text.replace("</body>", f"{footer_tag}\n</body>", 1)
        else:
            stamped = f"{text}\n{footer_tag}\n"
        html_path.write_text(stamped, encoding="utf-8")


def verify_author_links(site_dir: Path) -> list[str]:
    """Return HTML files under site_dir missing the required author footer."""
    files = sorted(site_dir.rglob("*.html"))
    if not files:
        return ["no HTML files generated"]
    return [
        path.relative_to(site_dir).as_posix()
        for path in files
        if AUTHOR_FOOTER not in path.read_text(encoding="utf-8")
    ]


def build(*, strict: bool = False) -> int:
    """Render manual chapters and rustdoc output into SITE."""
    SITE.mkdir(parents=True, exist_ok=True)
    docs = sorted((ROOT / "docs").glob("*.md")) + sorted(
        (ROOT / "docs" / "adr").glob("*.md")
    )
    sources = [("Overview", "index.html", ROOT / "README.md")]
    for path in docs:
        out_name = (
            "manual.html"
            if path.stem == "index"
            else f"{path.stem.lower()}.html"
        )
        sources.append((path.stem, out_name, path))
    nav = [(label, out_name) for label, out_name, _ in sources]
    if RUSTDOC.is_dir():
        nav.append(("Rust API", "api/pain001_fast/index.html"))
    for label, out_name, src_path in sources:
        body = render_markdown(src_path.read_text(encoding="utf-8"))
        (SITE / out_name).write_text(_page(label, body, nav), encoding="utf-8")
    _copy_and_stamp_rustdoc(RUSTDOC, SITE / "api")
    missing = verify_author_links(SITE)
    if strict and missing:
        for item in missing:
            print(f"ERROR: missing author link: {item}", file=sys.stderr)
        return 1
    print(f"Built HTML manual in {SITE}")
    return 0


def main(argv: list[str] | None = None) -> int:
    """CLI entry point for building the HTML manual."""
    args = sys.argv[1:] if argv is None else argv
    return build(strict="--strict" in args)


if __name__ == "__main__":
    raise SystemExit(main())
