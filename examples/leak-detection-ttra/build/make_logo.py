"""Extract the KFUPM primary and negative logos from the brand guideline (page 29) as transparent PNGs."""
import pathlib
import numpy as np
import pymupdf
from PIL import Image

GUIDE = r"G:\My Drive\All About Designing\KFUPM NEW Identity\KFUPM Brand Guidelines (1).pdf"
OUT = pathlib.Path(__file__).resolve().parent.parent / "assets"
TURQ = np.array([17, 95, 102], float)

doc = pymupdf.open(GUIDE)
page = doc[28]  # page 29: color versions


def grab(rect, dpi=600):
    pix = page.get_pixmap(dpi=dpi, clip=pymupdf.Rect(*rect))
    return np.frombuffer(pix.samples, np.uint8).reshape(pix.h, pix.w, pix.n)[..., :3].astype(float)


def trim(rgba, pad=4):
    a = rgba[..., 3]
    ys, xs = np.where(a > 8)
    return rgba[max(ys.min() - pad, 0):ys.max() + pad, max(xs.min() - pad, 0):xs.max() + pad]


# primary logo: turquoise on white
img = grab((820, 300, 1440, 450))
alpha = np.clip(((255 - img) / (255 - TURQ)).mean(axis=2), 0, 1)
rgba = np.zeros(img.shape[:2] + (4,), np.uint8)
rgba[..., :3] = TURQ.astype(np.uint8)
rgba[..., 3] = (alpha * 255).astype(np.uint8)
Image.fromarray(trim(rgba)).save(OUT / "logo_primary.png")

# negative logo: white on turquoise
img = grab((820, 600, 1440, 750))
alpha = np.clip(((img - TURQ) / (255 - TURQ)).mean(axis=2), 0, 1)
rgba = np.zeros(img.shape[:2] + (4,), np.uint8)
rgba[..., :3] = 255
rgba[..., 3] = (alpha * 255).astype(np.uint8)
Image.fromarray(trim(rgba)).save(OUT / "logo_negative.png")

for f in ("logo_primary.png", "logo_negative.png"):
    print(f, Image.open(OUT / f).size)
