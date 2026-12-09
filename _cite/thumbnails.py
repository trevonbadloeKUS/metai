"""
download each paper's image once, shrink it to a small thumbnail and save it in
images/papers/, so the Publications page doesn't depend on journal websites
(which often block images shown on other sites).

writes _data/paper_thumbs.yaml: citation id -> local thumbnail path.
only missing thumbnails are fetched; failures are retried on the next run.
"""

import io
import re
import urllib.request
from pathlib import Path

import yaml
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
CITATIONS = ROOT / "_data" / "citations.yaml"
OUT_DIR = ROOT / "images" / "papers"
MAP_FILE = ROOT / "_data" / "paper_thumbs.yaml"
MAX_WIDTH = 600

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/124.0 Safari/537.36",
    "Accept": "image/avif,image/webp,image/apng,image/*,*/*;q=0.8",
}


def slug(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")[:80]


def main():
    citations = yaml.safe_load(CITATIONS.read_text()) or []
    thumbs = yaml.safe_load(MAP_FILE.read_text()) if MAP_FILE.exists() else {}
    thumbs = thumbs or {}
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    fetched = failed = 0
    for citation in citations:
        _id = str(citation.get("id", "")).strip()
        url = str(citation.get("image", "")).strip()
        if not _id or not url.startswith("http"):
            continue

        name = slug(_id.replace("doi:", "")) + ".webp"
        path = OUT_DIR / name
        rel = f"images/papers/{name}"

        # already have it
        if path.exists() and thumbs.get(_id) == rel:
            continue

        try:
            request = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(request, timeout=30) as response:
                data = response.read()
            image = Image.open(io.BytesIO(data))
            image = image.convert("RGBA" if image.mode in ("RGBA", "LA", "P") else "RGB")
            if image.width > MAX_WIDTH:
                height = round(image.height * MAX_WIDTH / image.width)
                image = image.resize((MAX_WIDTH, height), Image.LANCZOS)
            image.save(path, "WEBP", quality=78, method=6)
            thumbs[_id] = rel
            fetched += 1
            print(f"saved {rel}")
        except Exception as error:
            failed += 1
            print(f"could not fetch image for {_id}: {error}")

    # forget entries whose citation is gone
    ids = {str(c.get("id", "")).strip() for c in citations}
    thumbs = {k: v for k, v in thumbs.items() if k in ids}

    MAP_FILE.write_text(
        "# DO NOT EDIT, GENERATED AUTOMATICALLY by _cite/thumbnails.py\n"
        + yaml.dump(dict(sorted(thumbs.items())), sort_keys=False, allow_unicode=True)
    )
    print(f"{fetched} new thumbnail(s), {failed} failed, {len(thumbs)} total")


if __name__ == "__main__":
    main()
