"""Turn the old site's Elementor HTML into plain Markdown for the body field.

Keeps headings, paragraphs, bold/italic, links and lists. Drops Elementor wrappers,
scripts, styles, forms and the "SHOW MORE" read-more widget. Images are not put in the
text: they are collected (in order) so the importer can use them as cover and gallery.
"""

import html
import re
import urllib.parse
from html.parser import HTMLParser

SKIP = {"script", "style", "noscript", "form", "svg", "button", "select", "textarea", "head", "title"}
BLOCK = {"p", "div", "section", "article", "figure", "figcaption", "table", "tr", "blockquote", "header", "footer"}
TRACKING = re.compile(r"^(fbclid|eid|fref|hc_ref|__tn__|__xts__.*|utm_.*|mc_.*|source|epa|gclid|gad_.*|gbraid|srsltid)$")
JUNK = re.compile(r"SHOW (MORE|LESS)\s*(\.\.\.|…)?|Image Swap on Hover with CSS|Card (Front|Back)", re.I)


def clean_href(href):
    """Drop tracking parameters (Facebook, Mailchimp, utm_*). Mailchimp click-tracking links
    carry a subscriber id and hide the real address, so they lose the link (text stays)."""
    if "list-manage.com/track" in href:
        return None
    parts = urllib.parse.urlsplit(href)
    query = [(k, v) for k, v in urllib.parse.parse_qsl(parts.query, keep_blank_values=True)
             if not TRACKING.match(k)]
    return urllib.parse.urlunsplit(parts._replace(query=urllib.parse.urlencode(query)))


class Converter(HTMLParser):
    def __init__(self, rewrite=None):
        super().__init__(convert_charrefs=True)
        self.rewrite = rewrite or (lambda href: href)
        self.out, self.images, self.links = [], [], []
        self.skip = 0
        self.lists = []
        self.href = None
        self.italic = 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in SKIP:
            self.skip += 1
        if self.skip:
            return
        if tag in BLOCK:
            self.out.append("\n\n")
        elif re.fullmatch(r"h[1-6]", tag):
            level = max(2, min(4, int(tag[1]) - 1))  # the page title is the only h1
            self.out.append("\n\n" + "#" * level + " ")
        elif tag == "br":
            self.out.append("\\\n")  # Markdown hard line break
        elif tag in ("strong", "b"):
            self.out.append("**")
        elif tag in ("em", "i") and "class" not in a:  # <i class="fa ..."> are icons
            self.italic += 1
            self.out.append("*")
        elif tag in ("ul", "ol"):
            self.lists.append(tag)
            self.out.append("\n")
        elif tag == "li":
            self.out.append("\n" + ("1. " if self.lists and self.lists[-1] == "ol" else "- "))
        elif tag == "a" and a.get("href", "").startswith(("http", "/", "mailto:")):
            self.href = clean_href(self.rewrite(a["href"]))
            if self.href:
                self.out.append("[")
        elif tag == "img":
            src = a.get("data-orig-file") or a.get("src") or ""
            if src:
                self.images.append({"src": src, "alt": a.get("alt", "").strip(),
                                    "id": a.get("data-attachment-id")})
        elif tag == "iframe" and a.get("src"):
            self.out.append(f"\n\n[{a['src']}]({a['src']})\n\n")

    def handle_endtag(self, tag):
        if tag in SKIP:
            self.skip = max(0, self.skip - 1)
            return
        if self.skip:
            return
        if tag == "br":  # the old editors often typed </br>, which browsers show as a line break
            self.out.append("\\\n")
        elif tag in BLOCK or re.fullmatch(r"h[1-6]", tag):
            self.out.append("\n\n")
        elif tag in ("strong", "b"):
            self.out.append("**")
        elif tag in ("em", "i") and self.italic:
            self.italic -= 1
            self.out.append("*")
        elif tag in ("ul", "ol") and self.lists:
            self.lists.pop()
            self.out.append("\n\n")
        elif tag == "a" and self.href:
            self.links.append(self.href)
            self.out.append(f"]({self.href})")
            self.href = None

    def handle_data(self, data):
        if not self.skip:
            self.out.append(re.sub(r"\s+", " ", data))


def tidy(md):
    md = JUNK.sub("", md)
    md = md.replace(" ", " ").replace("﻿", "")
    md = re.sub(r"\*\*\s*\*\*|(?<!\*)\*\s*\*(?!\*)", "", md)  # empty bold/italic
    md = re.sub(r"\*\*(\s+)(.*?)(\s*)\*\*", r"\1**\2**\3", md)  # spaces inside markers
    md = re.sub(r"\[\s*\]\([^)]*\)", "", md)  # links with no text (image links)
    md = re.sub(r"\[\s*(.*?)\s*\]\(", r"[\1](", md)
    md = re.sub(r"^#+\s*$", "", md, flags=re.M)  # empty headings
    md = re.sub(r"[ \t]+\n", "\n", md)
    md = re.sub(r"\\\n(?=[ \t]*(\n|$))", "", md)  # no line break at the end of a paragraph
    md = re.sub(r"(?m)^\\\n", "", md)  # nor at its start
    md = re.sub(r"(\\\n)+", lambda m: "\\\n", md)  # one break, not several
    md = re.sub(r"\n[ \t]+", "\n", md)
    md = re.sub(r"(?m)^(-|1\.) {2,}", r"\1 ", md)  # extra spaces would make a code block
    md = re.sub(r"(?m)^\* \*\*(.+?)\*\*\*$", r"***\1***", md)  # space after the opening italic
    md = re.sub(r"\n{3,}", "\n\n", md)
    return heading_levels(md.strip())


def heading_levels(md):
    """Start at ## and never skip a level: Elementor headings were picked by size."""
    last = 1

    def fix(m):
        nonlocal last
        last = min(len(m[1]), last + 1)
        return "#" * last + " "
    return re.sub(r"(?m)^(#+) ", fix, md)


def convert(source, rewrite=None):
    """Returns (markdown, images, links). rewrite(href) may change links first."""
    c = Converter(rewrite)
    c.feed(source)
    return tidy("".join(c.out)), c.images, c.links


def plain_text(source):
    text = re.sub(r"<[^>]+>", " ", source)
    return JUNK.sub("", re.sub(r"\s+", " ", html.unescape(text))).strip()
