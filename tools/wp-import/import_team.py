"""Turn the saved /about/team/ page into one file per person in content/team/, with photos in
assets/uploads/team/. Takes only what the page shows: name, role, team, year and photo.

Run from the repository root:  python tools/wp-import/import_team.py
Re-running replaces the imported people and nothing else.
"""

import json
import pathlib
import re

from common import OLD, front_matter, original_url, slugify
from page_events import read_events
from pictures import save_picture

OUT = pathlib.Path("content/team")
CURRENT_YEAR = "2026-27"
# Current members' cards have the name and role drawn in the picture, so they were read by eye
# into this git-ignored file: {"<picture file name>": ["<name>", "<role>"]}.
CARDS = OLD / "team-cards.json"
CARD_PHOTO = (64, 74, 1936, 1990)  # the photo part of a 2000x2500 card

GROUPS = {  # old page heading -> group in data/team.yml
    "General Coordinators": "General Coordinators", "Coordinators": "Coordinators",
    "Design": "Marketing – Design", "Social Media": "Marketing – Social Media",
    "IT": "Marketing – IT", "Videography": "Marketing – Videography",
    "Actions Team": "Actions", "Operations Team": "Operations",
    "Fundraising Team": "Fundraising"}
ROLE_GROUPS = [  # alumni: the first match in the role decides
    (r"General Coordinator", "General Coordinators"), (r"Coordinator", "Coordinators"),
    (r"Design", "Marketing – Design"), (r"Social Media", "Marketing – Social Media"),
    (r"\bIT\b", "Marketing – IT"), (r"Videography", "Marketing – Videography"),
    (r"Actions", "Actions"), (r"Operations", "Operations"), (r"\bFR\b|Fundraising", "Fundraising")]
# The old page repeats another person's name under this photo; the file name has the right one.
NAME_BY_PHOTO = {"Μυρτώ-Μενάγια-1-scaled.jpg": "Μυρτώ Μενάγια"}


def file_name(url):
    return original_url(url).rsplit("/", 1)[-1]


def current_members(events):
    cards = json.loads(CARDS.read_text("utf-8"))
    group = ""
    for event in events:
        if event[0] == "text":
            group = GROUPS.get(event[1], group)
        elif event[0] == "image":
            name, role = cards[file_name(event[1])]
            yield {"name": name, "role": role, "group": group, "year": CURRENT_YEAR,
                   "alumni": False, "photo": event[1], "crop": CARD_PHOTO}


def alumni(events):
    """Up to 2021 a person is one "html" widget: two photos (the first is the formal one), name
    headings, role. From 2022 it is a role heading, then an image with the name under it."""
    year, people, widget = "", [], ""
    role = []
    for event in events:
        if event[0] == "widget":
            if event[1] == "heading" and widget != "heading":
                role = []
            widget = event[1]
            if widget == "html":
                people.append({"names": [], "roles": [], "year": year})
            elif widget == "image":
                people.append({"names": [], "roles": role, "year": year})
        elif event[0] == "image":
            people[-1].setdefault("photo", event[1])
        elif re.fullmatch(r"20\d\d", event[1]):
            year = f"{int(event[1]) - 1}-{event[1][2:]}"  # "2026" = the team of 2025-26
        elif widget == "heading" and event[1] not in (".", "Alumni"):
            role.append(event[1])
        elif widget == "image":
            people[-1]["names"].append(event[1])
        elif widget == "html" and "Image Swap" not in event[1]:
            people[-1]["names" if event[2] else "roles"].append(event[1])
    for p in people:
        name = " ".join(p["names"]).replace(" -", "-")
        role = " ".join(p["roles"])
        group = next((g for pattern, g in ROLE_GROUPS if re.search(pattern, role)), "")
        yield {"name": NAME_BY_PHOTO.get(file_name(p["photo"]), name), "role": role,
               "group": group, "year": p["year"], "alumni": True, "photo": p["photo"], "crop": None}


def main():
    events = read_events(OLD / "team.html", "General Coordinators", "We're social")
    split = next(i for i, e in enumerate(events) if e[:2] == ("text", "Alumni"))
    for old in OUT.glob("*.md"):
        if 'imported: "wordpress"' in old.read_text("utf-8"):
            old.unlink()
    used, counts, order, no_group = set(), {}, {}, {}
    for p in [*current_members(events[:split]), *alumni(events[split:])]:
        slug = slugify(p["name"])
        if slug in used:
            print("  same name twice:", p["name"], p["year"])
            slug += "-" + p["year"]
        used.add(slug)
        counts[p["year"]] = counts.get(p["year"], 0) + 1
        block = (p["year"], "" if p["alumni"] else p["group"])  # keeps the old page's order
        order[block] = order.get(block, 0) + 1
        if not p["group"]:
            no_group[p["role"]] = no_group.get(p["role"], 0) + 1
        photo = save_picture(p["photo"], "team", slug, 800, p["crop"])
        fields = {"imported": "wordpress", "name": p["name"], "role": p["role"],
                  "group": p["group"], "photo": photo,
                  "photo_alt": f"Φωτογραφία: {p['name']}" if photo else None,
                  "year": p["year"], "alumni": p["alumni"], "weight": order[block]}
        (OUT / f"{slug}.md").write_text(front_matter(fields), "utf-8")
    print("per year:", counts, "total:", sum(counts.values()))
    print("roles without a group:", no_group)


if __name__ == "__main__":
    main()
