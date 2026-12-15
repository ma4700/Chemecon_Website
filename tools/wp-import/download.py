"""Download the old WordPress site's public data into docs/context/assets/old-site/.

Only the public REST endpoints the migration is allowed to read (posts, pages,
categories, media) plus the public team and partners pages. Never /users or
/comments. The folder is git-ignored: these raw files are never committed.

Run from the repository root:  python tools/wp-import/download.py
"""

import json
import pathlib
import urllib.request

SITE = "https://chemecon.org"
ENDPOINTS = ["posts", "pages", "categories", "media"]
HTML_PAGES = {"team.html": "/about/team/", "partners.html": "/partners/"}
OUT = pathlib.Path("docs/context/assets/old-site")
HEADERS = {"User-Agent": "site-migration-script"}


def fetch(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=HEADERS), timeout=60) as r:
        return r.read(), r.headers


def download_endpoint(name):
    """Read every page of one endpoint (100 items a page) into one JSON list."""
    items, page, pages = [], 1, 1
    while page <= pages:
        body, headers = fetch(f"{SITE}/wp-json/wp/v2/{name}?per_page=100&page={page}")
        items += json.loads(body)
        pages = int(headers.get("X-WP-TotalPages", "1"))
        page += 1
    (OUT / f"{name}.json").write_text(json.dumps(items, ensure_ascii=False, indent=1), "utf-8")
    print(f"{name}: {len(items)}")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name in ENDPOINTS:
        download_endpoint(name)
    for filename, path in HTML_PAGES.items():
        body, _ = fetch(SITE + path)
        (OUT / filename).write_bytes(body)
        print(f"{path} -> {filename}")


if __name__ == "__main__":
    main()
