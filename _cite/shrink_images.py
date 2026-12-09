"""
shrink oversized photos so pages load quickly.
any .jpg/.jpeg/.png in images/ or team/ larger than 1 MB, or wider/taller than
2000 px, is resized to 2000 px on its longest side and re-saved in place
(same file name, so no links change). photos are rotated upright first using
their camera orientation tag. originals stay in the git history.
"""

from pathlib import Path

from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parent.parent
FOLDERS = [ROOT / "images", ROOT / "team"]
MAX_BYTES = 1_000_000
MAX_SIDE = 2000
PORTRAIT_SIDE = 800  # team photos are shown small
SKIP = {"icons", "brand", "papers"}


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
                result = shrink(path)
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
