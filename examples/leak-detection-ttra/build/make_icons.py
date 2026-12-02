"""Line-icon set for the deck (KFUPM style: simple, modern line icons, round caps).
Draws every icon into one SVG sprite, renders it once with headless Chrome, then cuts it into PNGs:
assets/icons/<name>_turq.png (for light backgrounds) and <name>_white.png (for badges / dark slides)."""
import pathlib, subprocess, tempfile
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "icons"
OUT.mkdir(parents=True, exist_ok=True)
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

AH = lambda x, y, dx, dy: f'<path d="M{x-dx*5+dy*4} {y-dy*5-dx*4} L{x} {y} L{x-dx*5-dy*4} {y-dy*5+dx*4}"/>'  # arrowhead

ICONS = {
    "ruler": '<rect x="4" y="16" width="40" height="16" rx="2"/><path d="M10 16v6M16 16v9M22 16v6M28 16v9M34 16v6M40 16v9"/>',
    "diameter": '<circle cx="24" cy="24" r="17"/><path d="M14 34L34 14"/>' + AH(34, 14, .7, -.7) + AH(14, 34, -.7, .7),
    "drop": '<path d="M24 5C24 5 11 20 11 29a13 13 0 0 0 26 0C37 20 24 5 24 5Z"/><path d="M18 30a6 6 0 0 0 6 6"/>',
    "route": '<circle cx="9" cy="38" r="4"/><path d="M13 36C26 30 20 16 39 11"/>' + AH(39, 11, .97, -.26) + '<path d="M30 40h12"/>',
    "gauge": '<path d="M7 33A17 17 0 1 1 41 33"/><path d="M24 33L33 21"/><circle cx="24" cy="33" r="3"/><path d="M12 33h3M33 33h3M24 16v3"/>',
    "eyeoff": '<path d="M4 24C12 12 36 12 44 24C36 36 12 36 4 24Z"/><circle cx="24" cy="24" r="6"/><path d="M9 41L39 7"/>',
    "warning": '<path d="M24 6L44 40H4Z"/><path d="M24 18v11"/><circle cx="24" cy="34.5" r="1" fill="currentColor"/>',
    "flask": '<path d="M18 5h12M20 5v13L9 38a4 4 0 0 0 3.5 6h23a4 4 0 0 0 3.5-6L28 18V5"/><path d="M14 30h20"/>',
    "approved": '<path d="M17 5h14l12 12v14L31 43H17L5 31V17Z"/><path d="M16 24l6 6 11-12"/>',
    "pipe": '<path d="M4 17h40M4 31h40"/><path d="M13 13v22M35 13v22"/>',
    "pin": '<path d="M24 44S10 30 10 20a14 14 0 0 1 28 0c0 10-14 24-14 24Z"/><circle cx="24" cy="20" r="5"/>',
    "target": '<circle cx="24" cy="24" r="17"/><circle cx="24" cy="24" r="8"/><path d="M24 3v8M24 37v8M3 24h8M37 24h8"/>',
    "waves": '<circle cx="13" cy="24" r="4"/><path d="M21 16a11 11 0 0 1 0 16M27 10a19 19 0 0 1 0 28M33 4a27 27 0 0 1 0 40"/>',
    "thermo": '<path d="M19 8a5 5 0 0 1 10 0v21a9 9 0 1 1-10 0Z"/><path d="M24 14v19"/><circle cx="24" cy="35" r="3" fill="currentColor"/>',
    "laser": '<rect x="3" y="16" width="20" height="16" rx="2"/><path d="M23 24h21"/><path d="M30 18l4 3M30 30l4-3M38 17l3 2M38 31l3-2"/>',
    "pulse": '<path d="M3 34h11V14h10v20h21"/>',
    "amp": '<path d="M12 8L40 24L12 40Z"/><path d="M3 24h9M40 24h6"/><path d="M19 24h8M23 20v8"/>',
    "circulator": '<circle cx="24" cy="24" r="16"/><path d="M14 16A12 12 0 0 1 34 17"/>' + AH(34, 17, .6, .8) + '<path d="M35 30A12 12 0 0 1 15 32"/>' + AH(15, 32, -.6, -.8),
    "photodiode": '<path d="M18 14L34 24L18 34Z"/><path d="M34 14v20M4 24h14M34 24h10"/><path d="M6 4l8 8M14 4l8 8"/>' + AH(14, 12, .7, .7) + AH(22, 12, .7, .7),
    "adc": '<path d="M3 24c3-9 7-9 10 0s7 9 10 0"/><path d="M25 24h4"/>' + AH(29, 24, 1, 0) + '<rect x="32" y="12" width="13" height="24" rx="2"/><path d="M36 18v4M41 18v4M36 27v4M41 27v4"/>',
    "chip": '<rect x="13" y="13" width="22" height="22" rx="2"/><rect x="19" y="19" width="10" height="10"/><path d="M19 5v8M29 5v8M19 35v8M29 35v8M5 19h8M5 29h8M35 19h8M35 29h8"/>',
    "bell": '<path d="M11 35h26l-4-6V21a9 9 0 0 0-18 0v8Z"/><path d="M20 39a4 4 0 0 0 8 0M24 8v4"/>',
    "server": '<rect x="9" y="5" width="30" height="11" rx="2"/><rect x="9" y="19" width="30" height="11" rx="2"/><rect x="9" y="33" width="30" height="11" rx="2"/><path d="M15 10.5h2M15 24.5h2M15 38.5h2M24 10.5h9M24 24.5h9M24 38.5h9"/>',
    "lossdown": '<path d="M5 42h38M5 6v36"/><path d="M10 12L38 34"/>' + AH(38, 34, .79, .62) + '<path d="M14 20v2M22 26v2M30 32v2"/>',
    "funnel": '<path d="M6 8h36L28 25v13l-8 5V25Z"/>',
    "truck": '<path d="M4 12h25v21H4ZM29 19h9l6 7v7H29"/><circle cx="12" cy="36" r="4"/><circle cx="36" cy="36" r="4"/>',
    "scissors": '<circle cx="13" cy="35" r="6"/><circle cx="35" cy="35" r="6"/><path d="M17 30L37 6M31 30L11 6"/>',
    "price": '<path d="M5 6h17l20 20-17 17L5 23Z"/><circle cx="14" cy="15" r="3"/><path d="M20 27l8-8"/>',
    "search": '<circle cx="20" cy="20" r="13"/><path d="M30 30l13 13"/>',
    "chart": '<path d="M5 42h38M5 6v36"/><rect x="11" y="28" width="7" height="10"/><rect x="22" y="18" width="7" height="20"/><rect x="33" y="10" width="7" height="28"/>',
    "fiber": '<path d="M3 30C14 30 18 18 30 18h15"/><path d="M3 36C14 36 20 24 32 24h13"/><circle cx="41" cy="18" r="2" fill="currentColor"/><circle cx="41" cy="24" r="2" fill="currentColor"/>',
    "shield": '<path d="M24 4l17 6v12c0 11-7 18-17 22C14 40 7 33 7 22V10Z"/><path d="M16 23l6 6 10-11"/>',
    "dashboard": '<rect x="4" y="7" width="40" height="28" rx="2"/><path d="M17 43h14M24 35v8"/><path d="M10 27l7-8 6 5 9-11 6 6"/>',
}

CELL, COLS, SCALE = 64, 8, 4


def sprite(color, sw=2.6):
    names = list(ICONS)
    rows = (len(names) + COLS - 1) // COLS
    W, H = COLS * CELL, rows * CELL
    s = (f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" '
         f'fill="none" stroke="{color}" color="{color}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">')
    for i, n in enumerate(names):
        x, y = (i % COLS) * CELL + 8, (i // COLS) * CELL + 8
        s += f'<g transform="translate({x} {y})">{ICONS[n]}</g>'
    return s + "</svg>", W, H, names


for cname, col in (("turq", "#115F66"), ("white", "#FFFFFF"), ("green", "#009767")):
    svg, W, H, names = sprite(col, 3.4 if cname == "white" else 2.6)
    html = f'<!doctype html><html><body style="margin:0;background:transparent">{svg}</body></html>'
    with tempfile.TemporaryDirectory() as td:
        p = pathlib.Path(td) / "i.html"; p.write_text(html, encoding="utf-8")
        shot = pathlib.Path(td) / "i.png"
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--force-device-scale-factor={SCALE}",
                        f"--window-size={W},{H}", "--default-background-color=00000000", f"--screenshot={shot}", p.as_uri()],
                       check=True, capture_output=True)
        sheet = Image.open(shot)
        for i, n in enumerate(names):
            x, y = (i % COLS) * CELL * SCALE, (i // COLS) * CELL * SCALE
            sheet.crop((x + 4 * SCALE, y + 4 * SCALE, x + 60 * SCALE, y + 60 * SCALE)).save(OUT / f"{n}_{cname}.png")
        if cname == "turq":
            sheet.save(ROOT / "_build" / "icon_sheet_preview.png")
print("icons:", len(ICONS))
