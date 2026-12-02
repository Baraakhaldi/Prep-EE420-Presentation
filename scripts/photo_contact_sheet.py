"""Numbered contact sheets of every image in a folder (12 per sheet), so Claude can review a student's downloads.

    python photo_contact_sheet.py "<project>/Photos" "<scratchpad>/sheets" [--recursive] [--per 12]

Each tile shows its number, file name and pixel size; small images (< 1000 px wide) are flagged in red because
they look soft on a full-width slide. Prints an index (number → path) to match tiles back to files.
"""
import argparse, pathlib
from PIL import Image, ImageDraw, ImageFont, ImageOps

EXT = {".jpg", ".jpeg", ".png", ".webp", ".bmp", ".gif", ".tif", ".tiff", ".avif"}


def font(size):
    for f in ["arial.ttf", "DejaVuSans.ttf", "Arial.ttf"]:
        try:
            return ImageFont.truetype(f, size)
        except OSError:
            pass
    return ImageFont.load_default()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src"); ap.add_argument("out")
    ap.add_argument("--recursive", action="store_true"); ap.add_argument("--per", type=int, default=12)
    a = ap.parse_args()
    src, out = pathlib.Path(a.src), pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True)
    files = sorted(p for p in (src.rglob("*") if a.recursive else src.iterdir()) if p.suffix.lower() in EXT)
    if not files:
        print("no images found in", src); return
    cols, tw, th, cap = 4, 420, 300, 46
    f1, f2 = font(18), font(14)
    for s in range(0, len(files), a.per):
        chunk = files[s:s + a.per]; rows = (len(chunk) + cols - 1) // cols
        sheet = Image.new("RGB", (cols * tw, rows * (th + cap)), "white"); d = ImageDraw.Draw(sheet)
        for k, p in enumerate(chunk):
            x, y = (k % cols) * tw, (k // cols) * (th + cap); n = s + k + 1
            try:
                im = Image.open(p); w, h = im.size
                im = ImageOps.exif_transpose(im).convert("RGB"); im.thumbnail((tw - 12, th - 12))
                sheet.paste(im, (x + (tw - im.width) // 2, y + (th - im.height) // 2)); size = f"{w}×{h}"
            except Exception as e:  # noqa: BLE001
                w, size = 0, f"unreadable ({type(e).__name__})"
            d.rectangle([x + 4, y + 4, x + 44, y + 30], fill="#115F66"); d.text((x + 10, y + 7), str(n), font=f1, fill="white")
            d.text((x + 8, y + th + 2), p.name[:48], font=f2, fill="#1E2A2B")
            d.text((x + 8, y + th + 22), size, font=f2, fill="#DE5E5E" if w and w < 1000 else "#5B6B6C")
        path = out / f"sheet_{s // a.per + 1:02d}.png"; sheet.save(path); print("sheet:", path)
    print("\nindex:")
    for n, p in enumerate(files, 1):
        print(f"{n:3d}  {p}")


if __name__ == "__main__":
    main()
