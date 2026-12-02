"""Render PDF pages to PNG for visual QA (needs `pip install pymupdf pillow`).

    python render_pages.py Deck.pdf <scratchpad>/pages [--dpi 110] [--pages 2,5-7] [--sheet]

--sheet also writes a contact sheet of all rendered pages (3 per row) for a quick look at the whole deck.
"""
import argparse, pathlib
import pymupdf
from PIL import Image


def parse_pages(spec, n):
    if not spec:
        return list(range(n))
    out = []
    for part in spec.split(","):
        a, _, b = part.partition("-")
        out += list(range(int(a) - 1, int(b or a)))
    return [p for p in out if 0 <= p < n]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pdf"); ap.add_argument("out")
    ap.add_argument("--dpi", type=int, default=110); ap.add_argument("--pages"); ap.add_argument("--sheet", action="store_true")
    a = ap.parse_args()
    out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True)
    doc = pymupdf.open(a.pdf); paths = []
    for i in parse_pages(a.pages, len(doc)):
        p = out / f"page_{i + 1:02d}.png"; doc[i].get_pixmap(dpi=a.dpi).save(p); paths.append(p); print(p)
    if a.sheet and paths:
        ims = [Image.open(p) for p in paths]; w = 640; h = int(ims[0].height * w / ims[0].width)
        rows = (len(ims) + 2) // 3; sh = Image.new("RGB", (3 * w, rows * h), "white")
        for k, im in enumerate(ims):
            sh.paste(im.resize((w, h)), ((k % 3) * w, (k // 3) * h))
        sp = out / "sheet.png"; sh.save(sp); print("sheet:", sp)


if __name__ == "__main__":
    main()
