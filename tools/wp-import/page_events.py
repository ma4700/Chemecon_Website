"""Read a saved Elementor page as a flat list of events, in page order:
("widget", type), ("image", url, alt, link) and ("text", text, heading tag or "")."""

import re
from html.parser import HTMLParser

SKIP = {"script", "style", "noscript"}


class Events(HTMLParser):
    def __init__(self):
        super().__init__()
        self.events, self.skip, self.heading, self.link = [], 0, "", ""

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in SKIP:
            self.skip += 1
        elif tag == "img":
            src = a.get("data-orig-file") or a.get("src") or ""
            self.events.append(("image", src, (a.get("alt") or "").strip(), self.link))
        elif re.fullmatch(r"h[1-6]", tag):
            self.heading = tag
        elif tag == "a":
            self.link = a.get("href") or ""
        if "data-widget_type" in a:
            self.events.append(("widget", a["data-widget_type"].split(".")[0]))

    def handle_endtag(self, tag):
        if tag in SKIP:
            self.skip = max(0, self.skip - 1)
        elif re.fullmatch(r"h[1-6]", tag):
            self.heading = ""
        elif tag == "a":
            self.link = ""

    def handle_data(self, data):
        text = re.sub(r"\s+", " ", data).strip()
        if text and not self.skip:
            self.events.append(("text", text, self.heading))


def read_events(path, first, last):
    """The events from the first text equal to `first` up to the text `last`."""
    reader = Events()
    reader.feed(path.read_text("utf-8"))
    texts = [(i, e[1]) for i, e in enumerate(reader.events) if e[0] == "text"]
    start = next(i for i, t in texts if t == first)
    end = next(i for i, t in texts if t == last and i > start)
    return reader.events[start:end]
