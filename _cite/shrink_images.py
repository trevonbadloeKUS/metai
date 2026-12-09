"""
shrink oversized photos so pages load quickly.
any .jpg/.jpeg/.png in images/ or team/ larger than 1 MB, or wider/taller than
2000 px, is resized to 2000 px on its longest side and re-saved in place
(same file name, so no links change). photos are rotated upright first using
their camera orientation tag. originals stay in the git history.

large .png files with no transparency (photos and illustrations saved as png)
are converted to .jpg, which is usually 5-10x smaller, and every mention of the
old file name in the site's pages and data files is updated to the new name.
"""

from pathlib import Path

from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parent.parent
FOLDERS = [ROOT / "images", ROOT / "team"]
MAX_BYTES = 1_000_000
MAX_SIDE = 2000
PORTRAIT_SIDE = 800  # team photos are shown small
SKIP = {"icons", "brand", "papers"}
PNG_TO_JPG_BYTES = 400_000  # opaque pngs bigger than this become jpgs
TEXT_FILES = (".md", ".html", ".yaml", ".yml", ".scss", ".css", ".js")
SKIP_DIRS = {"_site", ".git", "node_modules", "vendor", ".jekyll-cache"}


def is_opaque(image):
    if image.mode in ("RGB", "L", "CMYK", "YCbCr"):
        return True
    if image.mode in ("RGBA", "LA"):
        return image.getchannel("A").getextrema()[0] == 255
    if image.mode == "P":
        return "transparency" not in image.info
    return False


def update_mentions(old, new):
    """replace old/path.png with new/path.jpg in the site's text files"""
    old_rel = str(old.relative_to(ROOT))
    new_rel = str(new.relative_to(ROOT))
    variants = {old_rel: new_rel, old_rel.replace(" ", "%20"): new_rel.replace(" ", "%20")}
    changed = 0
    for path in ROOT.rglob("*"):
        if path.suffix.lower() not in TEXT_FILES or SKIP_DIRS & set(path.relative_to(ROOT).parts):
            continue
        if not path.is_file():
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        new_text = text
        for a, b in variants.items():
            new_text = new_text.replace(a, b)
        if new_text != text:
            path.write_text(new_text, encoding="utf-8")
            changed += 1
    return changed


def png_to_jpg(path):
    """convert a big opaque png to jpg; returns (before, after) or None"""
    before = path.stat().st_size
    if path.suffix.lower() != ".png" or before <= PNG_TO_JPG_BYTES:
        return None
    new = path.with_suffix(".jpg")
    if new.exists():
        return None
    side = PORTRAIT_SIDE if "photos" in path.parts else MAX_SIDE
    with Image.open(path) as image:
        if getattr(image, "is_animated", False) or not is_opaque(image):
            return None
        image = ImageOps.exif_transpose(image)
        if max(image.size) > side:
            image.thumbnail((side, side), Image.LANCZOS)
        image.convert("RGB").save(new, "JPEG", quality=85, optimize=True, progressive=True)
    after = new.stat().st_size
    if after >= before * 0.7:
        new.unlink()
        return None
    update_mentions(path, new)
    path.unlink()
    return before, after


def shrink(path):
    before = path.stat().st_size
    side = PORTRAIT_SIDE if "photos" in path.parts else MAX_SIDE
    with Image.open(path) as image:
        too_big = max(image.size) > side
        if before <= MAX_BYTES and not too_big:
            return None
        image = ImageOps.exif_transpose(image)
        if max(image.size) > side:
            image.thumbnail((side, side), Image.LANCZOS)
        temp = path.with_name(path.name + ".tmp")
        if path.suffix.lower() in (".jpg", ".jpeg"):
            image.convert("RGB").save(temp, "JPEG", quality=82, optimize=True, progressive=True)
        else:
            image.save(temp, "PNG", optimize=True)
    after = temp.stat().st_size
    # only keep the new file if it is actually smaller
    if after >= before * 0.9:
        temp.unlink()
        return None
    temp.replace(path)
    return before, after


def main():
    total_before = total_after = count = 0
    for folder in FOLDERS:
        for path in sorted(folder.rglob("*")):
            if path.suffix.lower() not in (".jpg", ".jpeg", ".png"):
                continue
            if SKIP & set(path.relative_to(folder).parts):
                continue
            try:
                result = png_to_jpg(path) or (shrink(path) if path.exists() else None)
            except Exception as error:
                print(f"skipped {path}: {error}")
                continue
            if result:
                before, after = result
                total_before += before
                total_after += after
                count += 1
                print(f"{path.relative_to(ROOT)}: {before / 1e6:.1f} MB -> {after / 1e6:.2f} MB")
    print(f"{count} image(s) shrunk: {total_before / 1e6:.0f} MB -> {total_after / 1e6:.0f} MB")


if __name__ == "__main__":
    main()
