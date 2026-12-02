"""Write <demo folder>/assets/fonts.css with the KFUPM and IBM Plex fonts embedded as base64 data URIs.

Browsers block @font-face files over file://, so a demo opened by double-click (or from PowerPoint) falls back to
Arial unless the fonts are inside the CSS. Usage:
    python make_fonts_css.py <demo folder> [--fonts <folder with the .otf/.ttf files>]
Default fonts folder: the skill's assets/fonts. In the page: <link rel="stylesheet" href="assets/fonts.css">
then font-family: 'KFUPM' (weights 400/700/900) and 'IBM Plex Sans Arabic' (400/500/600/700).
"""
import argparse, base64, pathlib

HERE = pathlib.Path(__file__).resolve().parent
DEFAULT_FONTS = HERE.parents[1] / "assets" / "fonts"

# (family, weight, file name candidates)
FACES = [
    ("KFUPM", 400, ["KFUPM-Regular.otf"]),
    ("KFUPM", 700, ["KFUPM-Bold.otf"]),
    ("KFUPM", 900, ["KFUPM-Black.otf"]),
    ("IBM Plex Sans Arabic", 400, ["IBMPlexSansArabic-Regular.ttf"]),
    ("IBM Plex Sans Arabic", 500, ["IBMPlexSansArabic-Medium.ttf"]),
    ("IBM Plex Sans Arabic", 600, ["IBMPlexSansArabic-SemiBold.ttf"]),
    ("IBM Plex Sans Arabic", 700, ["IBMPlexSansArabic-Bold.ttf"]),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("demo_dir")
    ap.add_argument("--fonts", default=str(DEFAULT_FONTS))
    a = ap.parse_args()
    fonts = pathlib.Path(a.fonts)
    out = pathlib.Path(a.demo_dir) / "assets" / "fonts.css"
    out.parent.mkdir(parents=True, exist_ok=True)
    css, missing = [], []
    for fam, w, names in FACES:
        f = next((fonts / n for n in names if (fonts / n).exists()), None)
        if f is None:
            missing.append(f"{fam} {w}"); continue
        fmt, mime = ("opentype", "font/otf") if f.suffix.lower() == ".otf" else ("truetype", "font/ttf")
        b64 = base64.b64encode(f.read_bytes()).decode("ascii")
        css.append(f"@font-face{{font-family:'{fam}';font-weight:{w};font-style:normal;font-display:block;"
                   f"src:url(data:{mime};base64,{b64}) format('{fmt}');}}")
    out.write_text("\n".join(css) + "\n", encoding="utf-8")
    print(f"wrote {out} ({out.stat().st_size / 1e6:.1f} MB, {len(css)} faces)")
    if missing:
        print("missing (page will use fallback for these):", ", ".join(missing))


if __name__ == "__main__":
    main()
