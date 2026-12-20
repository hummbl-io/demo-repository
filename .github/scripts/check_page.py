"""Check the local demo fragment without requesting linked resources."""

from pathlib import Path

from html5lib import HTMLParser
from html5lib.html5parser import ParseError


def check_page(markup: str) -> None:
    parser = HTMLParser(strict=True, namespaceHTMLElements=False)
    try:
        fragment = parser.parseFragment(markup)
    except ParseError:
        raise ValueError("Invalid HTML in index.html") from None
    if not any("".join(node.itertext()).strip() for node in fragment.iter("h1")):
        raise ValueError("Expected a nonempty h1 in index.html")


if __name__ == "__main__":
    try:
        check_page(Path("index.html").read_text(encoding="utf-8"))
    except ValueError as error:
        raise SystemExit(str(error)) from None
