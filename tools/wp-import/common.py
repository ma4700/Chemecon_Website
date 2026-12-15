"""Helpers shared by the import scripts: paths, Greek-to-Latin file names, image downloads,
and writing front matter. Python standard library only."""

import json
import pathlib
import re
import unicodedata
import urllib.parse
import urllib.request

OLD = pathlib.Path("docs/context/assets/old-site")  # raw downloads, git-ignored
UPLOADS = pathlib.Path("assets/uploads")  # Pages CMS media folder; content stores /uploads/...
SITE = "https://chemecon.org"
HEADERS = {"User-Agent": "site-migration-script"}

GREEK = dict(zip("αβγδεζηθικλμνξοπρσςτυφχψω", [
    "a", "v", "g", "d", "e", "z", "i", "th", "i", "k", "l", "m", "n", "x", "o", "p", "r",
    "s", "s", "t", "y", "f", "ch", "ps", "o"]))
GREEK_PAIRS = {"ου": "ou", "ευ": "ev", "αυ": "av", "αι": "ai", "ει": "ei", "οι": "oi", "μπ": "b", "ντ": "nt", "γκ": "gk"}


def load(name):
    return json.loads((OLD / name).read_text("utf-8"))


def slugify(text, max_words=8):
    """Readable ASCII file name from a Greek or English title: "Επίσκεψη στον Papastratos"
    -> "episkepsi-ston-papastratos"."""
    text = urllib.parse.unquote(text).lower()
    text = "".join(c for c in unicodedata.normalize("NFD", text) if unicodedata.category(c) != "Mn")
    for pair, latin in GREEK_PAIRS.items():
        text = text.replace(pair, latin)
    text = "".join(GREEK.get(c, c) for c in text)
    words = re.findall(r"[a-z0-9]+", text)
    return "-".join(words[:max_words]) or "item"


def original_url(url):
    """The file on chemecon.org behind a Jetpack (i0.wp.com) or resized URL, without the
    "-300x200" size suffix WordPress adds to thumbnails."""
    url = url.replace("&#038;", "&").replace("&amp;", "&")
    url = re.sub(r"^https?://i\d\.wp\.com/", "https://", url).split("?")[0]
    return re.sub(r"-\d+x\d+(\.\w+)$", r"\1", url)


SAVED = {}  # file -> the old address it came from, for this run


def download_image(url, folder):
    """Save one image under assets/uploads/<folder>/ (once) and return the path content uses,
    e.g. /uploads/actions/poster.jpg. Returns None for files on other sites or that fail."""
    url = original_url(url)
    if urllib.parse.urlsplit(url).hostname not in ("chemecon.org", "www.chemecon.org"):
        return None  # only the old site's own files, never other sites'
    name = urllib.parse.unquote(url.rsplit("/", 1)[-1])
    stem, _, ext = name.rpartition(".")
    if ext.lower() not in ("jpg", "jpeg", "png", "gif", "webp"):
        return None
    target = UPLOADS / folder / f"{slugify(stem, 12)}.{ext.lower()}"
    if SAVED.setdefault(target, url) != url:  # another picture has this name: add its upload month
        month = "-".join(re.findall(r"/uploads/(\d{4})/(\d\d)/", url)[0])
        target = target.with_stem(f"{target.stem}-{month}")
        if SAVED.setdefault(target, url) != url:
            print(f"  two pictures named {target.name}: {url}")
            return None
    if not target.exists():
        quoted = urllib.parse.quote(url, safe=":/%")
        try:
            req = urllib.request.Request(quoted, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=60) as r:
                data = r.read()
        except OSError as err:
            print(f"  image failed: {url} ({err})")
            return None
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
    return "/" + target.relative_to("assets").as_posix()


def front_matter(fields, body=""):
    """A Markdown file with YAML front matter. Strings are written JSON-quoted (valid YAML),
    lists one item per line; empty values are left out."""
    lines = ["---"]
    for key, value in fields.items():
        if value in (None, "", [], False) and key != "alumni":
            continue
        if isinstance(value, list):
            lines.append(f"{key}:")
            for item in value:
                if isinstance(item, dict):
                    first = True
                    for k, v in item.items():
                        lines.append(f"  {'- ' if first else '  '}{k}: {json.dumps(v, ensure_ascii=False)}")
                        first = False
                else:
                    lines.append(f"  - {json.dumps(item, ensure_ascii=False)}")
        elif isinstance(value, bool) or isinstance(value, int):
            lines.append(f"{key}: {json.dumps(value)}")
        else:
            lines.append(f"{key}: {json.dumps(value, ensure_ascii=False)}")
    lines.append("---")
    text = "\n".join(lines) + "\n"
    if body.strip():
        text += "\n" + body.strip() + "\n"
    return text
