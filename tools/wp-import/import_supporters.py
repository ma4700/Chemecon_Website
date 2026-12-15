"""Turn the saved /partners/ page into one file per supporter in content/supporters/, with
logos in assets/uploads/supporters/. A company shown in two groups gets one file in each.

Run from the repository root:  python tools/wp-import/import_supporters.py
Re-running replaces the imported supporters and nothing else.
"""

import pathlib

from common import OLD, front_matter, original_url, slugify
from html2md import clean_href
from page_events import read_events
from pictures import save_picture

OUT = pathlib.Path("content/supporters")
GROUPS = {  # old page heading -> group in data/supporters.yml
    "Supporters": "Υποστηρικτές", "Συνεργάτες": "Συνεργάτες",
    "Printed Materials Sponsors": "Printed Materials", "Product Sponsors": "Product Sponsors",
    "Φορείς": "Φορείς", "Οργανισμοί": "Οργανισμοί", "Χορηγοί Εμπειρίας": "Χορηγοί Εμπειρίας",
    "Χορηγοί επικοινωνίας": "Χορηγοί Επικοινωνίας"}

# Logos with no name on the old page: the name was read from the logo.
NAME_BY_LOGO = {
    "elpe-gr": "Ελληνικά Πετρέλαια", "Oikogeneia-Stergiou-Logo-scaled": "Οικογένεια Στεργίου",
    "PapNewLogoShortGr": "Παπαδοπούλου", "IMG_1912-e1696964613497": "Unilever",
    "ALPLA-FamilyOfPioneers_blau_RGB-4": "ALPLA", "SOL_RGB1": "SOL Group",
    "papastratos": "Παπαστράτος", "Όμιλος-ΗΡΑΚΛΗΣ_Transparent_Gr-11": "Όμιλος Ηρακλής",
    "Logo_kampos_Chiou_GR_RGB": "Κάμπος Χίου", "CF8E6096-370D-4407-99B9-B31B87629FCB": "egg",
    "Untitled-design-1-2": "Feeju", "Untitled-design-2-1": "Madame Fraise",
    "Untitled-design-1-1": "Kudu Coffee",
    "Panorama-Epixeirimatikotitas": "Πανόραμα Επιχειρηματικότητας & Σταδιοδρομίας",
    "ConnectYourCity_Logo-e1696965073491": "Connect Your City", "nyc_logo": "New York College",
    "BCA_LOGO_College_outline-FINAL-scaled": "BCA College", "-ΝΕΚΤΑΡ-e1696965946105": "Nektar",
    "NUTREE-NEW-logo-e1696966280778": "Nutree",
    "Handpickers-Logo-e1696966590788": "Handpickers", "Bristot_Logo": "Bristot",
    "Logo_Mondelez": "Mondelez International", "bfresh": "bfresh spitiko",
    "conferience-logo-BLACK-LETTERS-White-background-1": "Conferience", "more": "more.com",
    "UNIPERFECT-Logo-2024": "Uniperfect", "IMG_8855_transparent": "DNA Voyagers",
    "1-Hermes-Logo-Blue-Main-Blue-BackgroundTransparent-Background": "Hermes",
    "s": "She Tells", "ΑΝΤ-logo-2026": "Athens Negotiations Tournament"}
# Typing mistakes in the old page's names.
NAME_FIXES = {"carrernet": "Careernet", "AISEC": "AIESEC", "Photograpy NTUA": "Photography NTUA",
              "ENTREPRENEUSHIP TALKS": "ENTREPRENEURSHIP TALKS", "VinesPro": "Vibes Pro",
              "hatziyannakis": "Hatziyiannakis"}
# An individual's personal profile, not an organisation's site: the link is left out.
NO_LINK = "linkedin.com/in/"


def main():
    for old in OUT.glob("*.md"):
        if 'imported: "wordpress"' in old.read_text("utf-8"):
            old.unlink()
    group, counts, used, unnamed, logos = "", {}, set(), [], {}
    for event in read_events(OLD / "partners.html", "Supporters", "We're social"):
        if event[0] == "text":
            group = GROUPS.get(event[1], group)
        if event[0] != "image":
            continue
        _, src, alt, link = event
        stem = original_url(src).rsplit("/", 1)[-1].rpartition(".")[0]
        name = NAME_BY_LOGO.get(stem) or NAME_FIXES.get(alt, alt)
        if not name:
            unnamed.append(f"{stem} ({group})")
            continue
        slug = base = slugify(name)
        n = 2
        while slug in used:
            slug, n = f"{base}-{n}", n + 1
        used.add(slug)
        if src not in logos:  # the same file in two groups is saved once
            logos[src] = save_picture(src, "supporters", slug, 600)
        counts[group] = counts.get(group, 0) + 1
        url = clean_href(link) if link.startswith("http") and NO_LINK not in link else None
        fields = {"imported": "wordpress", "name": name, "logo": logos[src], "website": url,
                  "group": group, "weight": counts[group]}
        (OUT / f"{slug}.md").write_text(front_matter(fields), "utf-8")
    print("per group:", counts, "total:", sum(counts.values()))
    print("skipped, no name:", unnamed)


if __name__ == "__main__":
    main()
