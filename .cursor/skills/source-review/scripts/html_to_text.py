#!/usr/bin/env python3
"""Strip HTML to readable text for source-review.

Usage:
  python html_to_text.py page.html
  python html_to_text.py - < page.html
  python html_to_text.py --max-chars 20000 page.html
"""

from __future__ import annotations

import argparse
import re
import sys
from html.parser import HTMLParser
from pathlib import Path


DROP_TAGS = frozenset(
    {
        "script",
        "style",
        "noscript",
        "svg",
        "iframe",
        "nav",
        "footer",
        "header",
        "aside",
        "form",
        "button",
    }
)

BLOCK_TAGS = frozenset(
    {
        "p",
        "div",
        "section",
        "article",
        "main",
        "li",
        "tr",
        "h1",
        "h2",
        "h3",
        "h4",
        "h5",
        "h6",
        "br",
        "hr",
        "pre",
        "blockquote",
        "ul",
        "ol",
        "table",
        "thead",
        "tbody",
        "figure",
        "figcaption",
    }
)


class _TextExtractor(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self._chunks: list[str] = []
        self._skip_depth = 0
        self._in_pre = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        t = tag.lower()
        if t in DROP_TAGS:
            self._skip_depth += 1
            return
        if self._skip_depth:
            return
        if t == "pre":
            self._in_pre = True
        if t in BLOCK_TAGS or t == "br":
            self._chunks.append("\n")

    def handle_endtag(self, tag: str) -> None:
        t = tag.lower()
        if t in DROP_TAGS and self._skip_depth:
            self._skip_depth -= 1
            return
        if self._skip_depth:
            return
        if t == "pre":
            self._in_pre = False
        if t in BLOCK_TAGS:
            self._chunks.append("\n")

    def handle_data(self, data: str) -> None:
        if self._skip_depth:
            return
        if self._in_pre:
            self._chunks.append(data)
            return
        text = data.strip()
        if text:
            self._chunks.append(text + " ")

    def text(self) -> str:
        raw = "".join(self._chunks)
        raw = re.sub(r"[ \t]+\n", "\n", raw)
        raw = re.sub(r"\n{3,}", "\n\n", raw)
        raw = re.sub(r"[ \t]{2,}", " ", raw)
        # Common IEEE / publisher noise
        noise = [
            r"Authorized licensed use limited to:.*?Restrictions apply\.",
            r"Downloaded on .*? from IEEE Xplore\..*?(?=\n|$)",
            r"978-\d[\d\-]+/\d+\.\d+ ©\d+ IEEE",
        ]
        for pat in noise:
            raw = re.sub(pat, "", raw, flags=re.I | re.S)
        return raw.strip()


def html_to_text(html: str) -> str:
    parser = _TextExtractor()
    parser.feed(html)
    parser.close()
    return parser.text()


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("path", help="HTML file path, or '-' for stdin")
    ap.add_argument(
        "--max-chars",
        type=int,
        default=0,
        help="If >0, truncate output to this many characters",
    )
    args = ap.parse_args()

    if args.path == "-":
        html = sys.stdin.read()
    else:
        html = Path(args.path).read_text(encoding="utf-8", errors="replace")

    text = html_to_text(html)
    if args.max_chars and len(text) > args.max_chars:
        text = text[: args.max_chars].rstrip() + "\n\n[truncated]\n"
    sys.stdout.write(text)
    if not text.endswith("\n"):
        sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
