"""Check the demo page locally, without making requests to linked sites."""

from html.parser import HTMLParser
from pathlib import Path

VOID = {
    "area",
    "base",
    "br",
    "col",
    "embed",
    "hr",
    "img",
    "input",
    "link",
    "meta",
    "param",
    "source",
    "track",
    "wbr",
}


class DemoPage(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags = []
        self.heading = False

    def handle_starttag(self, tag, attrs):
        if tag not in VOID:
            self.tags.append(tag)

    def handle_endtag(self, tag):
        if not self.tags or self.tags.pop() != tag:
            raise SystemExit("Unexpected closing tag in index.html")

    def handle_data(self, data):
        if "h1" in self.tags and data.strip():
            self.heading = True

    def close(self):
        super().close()
        if self.tags or not self.heading:
            raise SystemExit("Expected balanced markup and a nonempty h1 in index.html")


if __name__ == "__main__":
    page = DemoPage()
    page.feed(Path("index.html").read_text(encoding="utf-8"))
    page.close()
