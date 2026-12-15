"""Turn the old site's posts (and the old pages that describe one action) into actions in
content/actions/, with their images in assets/uploads/actions/.

Reads the files download.py saved. Run from the repository root:
    python tools/wp-import/import_actions.py
Re-running overwrites the imported files (marked 'imported: "wordpress"') and nothing else.
"""

import html
import pathlib
import re
import urllib.parse

from common import SITE, download_image, front_matter, load, slugify
from html2md import convert, plain_text

OUT = pathlib.Path("content/actions")

# Every old post sat in one WordPress category ("upcoming"), so the category is chosen here,
# by post id. Chemecon's own actions get their category; job ads and other organisations'
# events are "opportunities"; everything else (student articles, guides) is "articles".
POST_CATEGORY = {
    "chemexpo": [3902, 3890],
    "visits": [3874, 3845, 807, 801],
    "opportunities": [
        3861, 3817, 2896, 2858, 2764, 2747, 2367, 2331, 2310, 2017, 1441, 1305, 1273, 1268,
        1251, 1242, 1240, 1235, 1219, 1190, 1185, 1182, 1173, 1156, 1154, 1153, 1130, 1112,
        1094, 1009, 980, 781, 745, 737, 718, 712, 657, 655, 653, 644, 641, 623, 601],
}
DEFAULT_CATEGORY = "articles"

# Posts not imported: their text gives named people's e-mail addresses (old job ads, a
# competition contact). Import them only after the maintainer decides what to do with them.
SKIP_POSTS = {
    1130: "EESTech Challenge 2020: a student's personal e-mail",
    1219: "Internships at Johnson & Johnson: two employees' e-mails",
    1235: "Korres Junior NPD Manager: an employee's e-mail",
    1251: "Θέση Χημικού Μηχανικού στην Korres: two employees' e-mails",
    1273: "Sustainability Manager @ KORRES: an employee's e-mail",
    3817: "Θέσεις Εργασίας στην elbisco: an employee's e-mail",
}

# Old WordPress pages that describe one action, and their category.
PAGE_CATEGORY = {
    1429: "chemdays",           # EcoChem Day
    1178: "networking-events",  # e-Round Table
    542: "networking-events",   # Στρογγυλή τράπεζα
    1140: "seminars",           # Hard Skills Seminar | Microsoft Word & Excel
    1054: "seminars",           # 2ο Σεμινάριο – Νοέμβριος 2019
    752: "seminars",            # Microsoft Seminar
    688: "seminars",            # WordPress Seminar
    689: "seminars",            # Meet the Arduino
    276: "seminars",            # Νοέμβριος 2018 – 2ο Σεμινάριο
    269: "seminars",            # Νοέμβριος 2018 – 1ο Σεμινάριο
    1107: "visits",             # Chemecon Goes to Papoutsanis!
    1076: "visits",             # Chemecon goes to Volos
    288: "visits",              # Επίσκεψη Παυλίδης – Mondelez
    281: "visits",              # Θεσσαλονίκη – Δεκέμβριος 2018
}
# Old pages rebuilt by hand, for links inside imported text (old actions are added on top).
PAGE_LINKS = {"/": "/", "/members/": "/join/", "/about/": "/about/", "/about/team/": "/team/",
              "/partners/": "/supporters/", "/podcast/": "/actions/podcast/",
              "/contact/": "/contact/", "/chemexpo/": "/chemexpo/", "/actions/": "/actions/"}
# Slugs that would clash with a category page (/actions/<category>/).
RESERVED = {"seminars", "visits", "networking-events", "chemdays", "podcast", "chemexpo",
            "articles", "opportunities"}


def old_path(link):
    """/old/path/ from a full old-site link, decoded so Hugo writes a readable alias."""
    return urllib.parse.unquote(link.replace(SITE, "")) or "/"


def summary_from(excerpt, limit=280):
    text = plain_text(excerpt).replace("[…]", "").replace("[&hellip;]", "").strip()
    if len(text) <= limit:
        return text
    cut = text[:limit]
    end = max(cut.rfind(". "), cut.rfind("! "), cut.rfind("; "))
    return cut[: end + 1] if end > limit // 2 else cut[: cut.rfind(" ")] + "…"


def choose_slug(item, used):
    raw = item["slug"]
    if raw.startswith("elementor-") or "%" in raw or re.fullmatch(r"[\d-]+", raw):
        raw = html.unescape(item["title"]["rendered"])
    slug = slugify(raw)
    if slug in RESERVED:
        slug += "-action"
    base, n = slug, 2
    while slug in used:
        slug, n = f"{base}-{n}", n + 1
    used.add(slug)
    return slug


def link_rewriter(links):
    """Links to the old site point to the new addresses; unknown ones stay as they were."""
    def rewrite(href):
        parts = urllib.parse.urlsplit(href)
        if parts.hostname not in ("chemecon.org", "www.chemecon.org"):
            return href
        new = links.get(urllib.parse.unquote(parts.path or "/"))
        return new + (f"#{parts.fragment}" if parts.fragment and new != "/join/" else "") if new else href
    return rewrite


def to_action(item, slug, category, media, rewrite):
    title = html.unescape(item["title"]["rendered"]).strip()
    body, images, _ = convert(item["content"]["rendered"], rewrite)
    # The first image is the cover; the rest become the gallery. Old images have no alt text,
    # so the action's title stands in (editors can improve it in the CMS).
    pictures = []
    for img in images:
        meta = media.get(int(img["id"])) if (img["id"] or "").isdigit() else None
        src = meta["source_url"] if meta else img["src"]
        path = download_image(src, "actions")
        alt = img["alt"] or (meta or {}).get("alt_text", "") or title
        if path and path not in [p["image"] for p in pictures]:
            pictures.append({"image": path, "alt": alt})
    cover = pictures[0] if pictures else {}
    fields = {
        "imported": "wordpress",
        "title": title,
        "date": item["date"][:10],
        "categories": category,
        "cover": cover.get("image"),
        "cover_alt": cover.get("alt"),
        "summary": summary_from(item.get("excerpt", {}).get("rendered", "") or item["content"]["rendered"]),
        "gallery": pictures[1:],
        "aliases": [old_path(item["link"])],
    }
    (OUT / f"{slug}.md").write_text(front_matter(fields, body), "utf-8")
    return len(pictures)


def main():
    media = {m["id"]: m for m in load("media.json")}
    for old in OUT.glob("*.md"):
        if 'imported: "wordpress"' in old.read_text("utf-8"):
            old.unlink()
    used = {p.stem for p in OUT.glob("*.md")}
    by_id = {pid: cat for cat, ids in POST_CATEGORY.items() for pid in ids}
    counts, url_map = {}, []
    work = [(p, by_id.get(p["id"], DEFAULT_CATEGORY)) for p in load("posts.json")
            if p["id"] not in SKIP_POSTS]
    pages = {p["id"]: p for p in load("pages.json")}
    work += [(pages[pid], cat) for pid, cat in PAGE_CATEGORY.items()]
    slugs = [choose_slug(item, used) for item, _ in work]
    links = dict(PAGE_LINKS)
    links.update({old_path(item["link"]): f"/actions/{slug}/" for (item, _), slug in zip(work, slugs)})
    rewrite = link_rewriter(links)
    for (item, category), slug in zip(work, slugs):
        n_images = to_action(item, slug, category, media, rewrite)
        counts[category] = counts.get(category, 0) + 1
        url_map.append(f"{old_path(item['link'])} -> /actions/{slug}/ ({n_images} images)")
    print("\n".join(url_map))
    print("per category:", counts)
    print("skipped:", "; ".join(SKIP_POSTS.values()))


if __name__ == "__main__":
    main()
