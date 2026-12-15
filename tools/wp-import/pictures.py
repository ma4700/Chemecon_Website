"""Download a portrait or logo, shrink it and save it under assets/uploads/. Needs Pillow
(pip install pillow). Re-saving also removes hidden camera data such as the GPS position."""

import io
import urllib.parse
import urllib.request

from PIL import Image, ImageOps

from common import HEADERS, OLD, UPLOADS, original_url, slugify

CACHE = OLD / "pictures"  # originals, git-ignored


def fetch(url):
    """The original file from chemecon.org, downloaded once."""
    url = original_url(url)
    if urllib.parse.urlsplit(url).hostname != "chemecon.org":
        raise ValueError(f"not an old-site file: {url}")
    path = urllib.parse.unquote(urllib.parse.urlsplit(url).path)
    cached = CACHE / path.split("/uploads/")[-1].replace("/", "_")
    if not cached.exists():
        request = urllib.request.Request(urllib.parse.quote(url, safe=":/%"), headers=HEADERS)
        with urllib.request.urlopen(request, timeout=120) as r:
            CACHE.mkdir(parents=True, exist_ok=True)
            cached.write_bytes(r.read())
    return cached.read_bytes()


def save_picture(url, folder, name, size, crop=None):
    """Save as <folder>/<name>.jpg (.png if it has transparency), at most size x size, and
    return the path content uses. None if the download fails."""
    try:
        img = ImageOps.exif_transpose(Image.open(io.BytesIO(fetch(url))))
    except (OSError, ValueError) as err:
        print(f"  picture failed: {url} ({err})")
        return None
    if crop:
        img = img.crop(crop)
    see_through = "transparency" in img.info or img.mode in ("RGBA", "LA", "PA")
    img = img.convert("RGBA" if see_through else "RGB")
    img.thumbnail((size, size))
    clean = Image.new(img.mode, img.size)  # a fresh image carries no camera data
    clean.paste(img)
    target = UPLOADS / folder / f"{slugify(name, 12)}.{'png' if see_through else 'jpg'}"
    target.parent.mkdir(parents=True, exist_ok=True)
    clean.save(target, optimize=True, **({} if see_through else {"quality": 85}))
    return "/" + target.relative_to("assets").as_posix()
