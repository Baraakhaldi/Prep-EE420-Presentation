"""Brand-colored diagrams for the deck (KFUPM palette, KFUPM Display + IBM Plex Sans Arabic).
SVGs are rendered to transparent PNGs with headless Chrome; raster parts (matrix, waterfall) use numpy/PIL."""
import base64, io, math, pathlib, subprocess, tempfile
import numpy as np
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

TURQ, GREEN, BEIGE, SAND = "#115F66", "#009767", "#ECE0C7", "#AA8C6D"
YELLOW, BLUE, GRAY, ERR, INK = "#F0BA4F", "#71B8D4", "#ADACAD", "#DE5E5E", "#1E2A2B"
BODY = "'IBM Plex Sans Arabic', 'Segoe UI', sans-serif"
HEAD = "'KFUPM', 'Segoe UI', sans-serif"
SKEW = math.tan(math.radians(5))


def render_svg(name, svg, w, h, scale=3):
    html = f"""<!doctype html><html><head><meta charset="utf-8"><style>
html,body{{margin:0;padding:0;background:transparent;overflow:hidden}}
svg{{display:block}} text{{font-family:{BODY}}} .h{{font-family:{HEAD};font-weight:700}}
</style></head><body>{svg}</body></html>"""
    with tempfile.TemporaryDirectory() as td:
        p = pathlib.Path(td) / "a.html"
        p.write_text(html, encoding="utf-8")
        shot = pathlib.Path(td) / "a.png"
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                        f"--force-device-scale-factor={scale}", f"--window-size={w},{h}",
                        "--default-background-color=00000000", f"--screenshot={shot}", p.as_uri()],
                       check=True, capture_output=True)
        Image.open(shot).save(OUT / name)
    print("wrote", name)


def png_data(img):
    b = io.BytesIO(); img.save(b, "PNG")
    return "data:image/png;base64," + base64.b64encode(b.getvalue()).decode()


def hexrgb(h):
    h = h.lstrip("#"); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


# ---------------------------------------------------------------- FAST matrix
def make_matrix(color=GREEN, cols=16, rows=12, cell=150, seed=7, name="matrix_green.png"):
    """Grid of squares skewed 5 deg; bold / medium / light units of vertical bars, rising to the right."""
    rng = np.random.default_rng(seed)
    W, H = cols * cell, rows * cell
    from PIL import ImageDraw
    img = Image.new("RGBA", (W + int(H * SKEW) + cell, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    units = {"bold": (4, 0.13), "medium": (3, 0.085), "light": (3, 0.045)}
    # staircase profile: filled height per column grows to the right with steps
    heights = []
    hcur = 2
    for c in range(cols):
        if rng.random() < 0.75:
            hcur = min(rows, hcur + int(rng.integers(0, 3)))
        heights.append(hcur)
    col_rgb = hexrgb(color)
    for c in range(cols):
        top = heights[c]
        for r in range(rows):  # r=0 bottom row
            if r >= top:
                continue
            frac = r / max(top, 1)
            kind = "bold" if frac < 0.35 else ("medium" if frac < 0.7 else "light")
            if rng.random() < 0.06:
                continue  # broken segments
            n, bw = units[kind]
            y1 = H - r * cell
            y0 = y1 - cell
            for i in range(n):
                xb = c * cell + cell * (0.12 + i * 0.22)
                w = cell * bw
                # skew: shift right as we go up
                s0 = (H - y1) * SKEW
                s1 = (H - y0) * SKEW
                poly = [(xb + s0, y1), (xb + w + s0, y1), (xb + w + s1, y0), (xb + s1, y0)]
                d.polygon(poly, fill=col_rgb + (255,))
    img.save(OUT / name)
    print("wrote", name, img.size)


# ---------------------------------------------------------------- route (slide 2 / 8)
def route_svg(coverage=False):
    W, H = 1600, 420
    xw, xe, y = 120, 1480, 220
    n = 11
    st = [xw + i * (xe - xw) / (n - 1) for i in range(n)]
    s = f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">'
    if coverage:
        half = (xe - xw) / (n - 1) / 2
        for i, x in enumerate(st):
            fill = "#D9EDE6" if i % 2 == 0 else "#C3E3D7"
            s += f'<rect x="{x-half:.1f}" y="{y-46}" width="{2*half:.1f}" height="92" fill="{fill}"/>'
            s += f'<line x1="{x:.1f}" y1="{y-46}" x2="{x:.1f}" y2="{y+46}" stroke="{GREEN}" stroke-width="2" stroke-dasharray="6 6"/>'
        s += f'<text x="{(st[4]+st[5])/2:.1f}" y="{y-62}" font-size="34" fill="{GREEN}" text-anchor="middle" font-weight="600">one interrogator per pump station · ~55 km each way</text>'
    s += f'<line x1="{xw}" y1="{y}" x2="{xe}" y2="{y}" stroke="{TURQ}" stroke-width="16" stroke-linecap="round"/>'
    # octagon stations
    def octa(cx, cy, r):
        pts = []
        for k in range(8):
            a = math.radians(22.5 + 45 * k)
            pts.append(f"{cx + r*math.cos(a):.1f},{cy + r*math.sin(a):.1f}")
        return f'<polygon points="{" ".join(pts)}" fill="{YELLOW}" stroke="#fff" stroke-width="4"/>'
    for x in st:
        s += octa(x, y, 20)
    s += f'<text x="{xw}" y="{y+90}" class="h" font-size="40" fill="{TURQ}" text-anchor="middle">Yanbu</text>'
    s += f'<text x="{xw}" y="{y+124}" font-size="24" fill="{INK}" text-anchor="middle">Red Sea terminal</text>'
    s += f'<text x="{xe}" y="{y+90}" class="h" font-size="40" fill="{TURQ}" text-anchor="middle">Abqaiq</text>'
    s += f'<text x="{xe}" y="{y+124}" font-size="24" fill="{INK}" text-anchor="middle">Eastern Province</text>'
    lon_y, lon_a = 38.06, 49.67
    X = lambda lon: xw + (lon - lon_y) / (lon_a - lon_y) * (xe - xw)
    if not coverage:
        for nm, lon in (("Afif", 42.9), ("Dawadmi", 44.39)):
            s += f'<line x1="{X(lon):.1f}" y1="{y+30}" x2="{X(lon):.1f}" y2="{y+62}" stroke="{INK}" stroke-width="2"/>'
            s += f'<text x="{X(lon):.1f}" y="{y+90}" font-size="26" fill="{INK}" text-anchor="middle">{nm}</text>'
        s += f'<text x="{(X(42.9)+X(44.39))/2:.1f}" y="{y+124}" font-size="22" fill="{ERR}" text-anchor="middle" font-weight="600">pump stations hit by drones, 2019</text>'
        s += f'<text x="{W/2}" y="{y-60}" font-size="26" fill="{INK}" text-anchor="middle">~1,200 km · 11 pump stations as built · schematic, not to scale</text>'
    else:
        lx = (st[2] + st[3]) / 2 + 18
        s += f'<circle cx="{lx:.1f}" cy="{y}" r="16" fill="{ERR}"/><circle cx="{lx:.1f}" cy="{y}" r="30" fill="none" stroke="{ERR}" stroke-width="4" opacity=".6"/>'
        s += f'<text x="{lx:.1f}" y="{y+90}" font-size="34" fill="{ERR}" text-anchor="middle" font-weight="700">leak → located to ~10 m</text>'
    s += "</svg>"
    return s, W, H


# ---------------------------------------------------------------- cross section (slides 1, 9)
def section_svg():
    W, H = 1420, 820
    m = 200  # px per metre
    cx, cy, r = 470, 560, 122
    surf = cy - r - m * 1.0
    s = f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">'
    s += f'<rect x="0" y="{surf}" width="{W}" height="{H-surf}" fill="{BEIGE}"/>'
    s += f'<path d="M210 {surf} L250 {H} L700 {H} L740 {surf} Z" fill="#E2D3B3"/>'  # backfilled trench
    s += f'<line x1="0" y1="{surf}" x2="{W}" y2="{surf}" stroke="{SAND}" stroke-width="5"/>'
    s += f'<text x="20" y="{surf-16}" font-size="30" fill="{INK}">ground surface</text>'
    # warning tape
    s += f'<rect x="380" y="{surf+70}" width="180" height="10" fill="{YELLOW}"/>'
    s += f'<text x="580" y="{surf+82}" font-size="30" fill="{INK}">warning tape</text>'
    # depth marker
    s += f'<line x1="300" y1="{surf}" x2="300" y2="{cy-r}" stroke="{INK}" stroke-width="2" marker-start="url(#a)" marker-end="url(#a)"/>'
    s += f'<text x="290" y="{(surf+cy-r)/2+8}" font-size="30" fill="{INK}" text-anchor="end">~1 m cover</text>'
    s += f'<defs><marker id="a" markerWidth="10" markerHeight="10" refX="5" refY="5" orient="auto"><path d="M0,5 L10,5" stroke="{INK}"/></marker></defs>'
    # rings from leak
    lx, ly = cx + r * math.sin(math.radians(120)), cy - r * math.cos(math.radians(120))
    for rr, op in ((60, .9), (110, .6), (160, .35), (210, .18)):
        s += f'<circle cx="{lx:.1f}" cy="{ly:.1f}" r="{rr}" fill="none" stroke="{ERR}" stroke-width="5" opacity="{op}"/>'
    # pipe
    s += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#4F6E72"/>'
    s += f'<circle cx="{cx}" cy="{cy}" r="{r-12}" fill="#2E3B3C"/>'
    s += f'<text x="{cx}" y="{cy-6}" class="h" font-size="38" fill="#fff" text-anchor="middle">40-in</text>'
    s += f'<text x="{cx}" y="{cy+28}" font-size="30" fill="#D7E0E0" text-anchor="middle">water</text>'
    # leak jet
    s += f'<path d="M{lx:.1f} {ly:.1f} l46 26 l-10 14 z" fill="{ERR}"/>'
    s += f'<circle cx="{lx:.1f}" cy="{ly:.1f}" r="9" fill="{ERR}" stroke="#fff" stroke-width="3"/>'
    # cable at 2 o'clock, 15-30 cm from wall
    dist = r + 0.22 * m + 14
    kx, ky = cx + dist * math.sin(math.radians(60)), cy - dist * math.cos(math.radians(60))
    s += f'<circle cx="{kx:.1f}" cy="{ky:.1f}" r="18" fill="#fff" stroke="{TURQ}" stroke-width="4"/>'
    s += f'<circle cx="{kx:.1f}" cy="{ky:.1f}" r="11" fill="{GREEN}"/>'
    # clock guide
    s += f'<line x1="{cx}" y1="{cy}" x2="{kx:.1f}" y2="{ky:.1f}" stroke="{TURQ}" stroke-width="2" stroke-dasharray="6 6"/>'
    # labels
    s += f'<line x1="{kx+20:.1f}" y1="{ky-8:.1f}" x2="800" y2="{ky-60:.1f}" stroke="{INK}" stroke-width="2"/>'
    s += f'<text x="808" y="{ky-62:.1f}" class="h" font-size="38" fill="{TURQ}">Fiber cable in duct</text>'
    s += f'<text x="808" y="{ky-28:.1f}" font-size="30" fill="{INK}">2 o’clock, 15–30 cm from pipe wall</text>'
    s += f'<line x1="{lx+40:.1f}" y1="{ly+30:.1f}" x2="800" y2="{ly+90:.1f}" stroke="{INK}" stroke-width="2"/>'
    s += f'<text x="808" y="{ly+96:.1f}" class="h" font-size="38" fill="{ERR}">Leak</text>'
    s += f'<text x="808" y="{ly+130:.1f}" font-size="30" fill="{INK}">noise + soil temperature change</text>'
    s += f'<text x="808" y="{ly+160:.1f}" font-size="30" fill="{INK}">travel to the cable</text>'
    s += "</svg>"
    return s, W, H


# ---------------------------------------------------------------- pulse & echo (slide 5)
def pulse_svg():
    W, H = 1460, 640
    s = f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">'
    s += f'<defs><marker id="g" markerWidth="12" markerHeight="12" refX="10" refY="6" orient="auto"><path d="M0,0 L12,6 L0,12 z" fill="{GREEN}"/></marker>'
    s += f'<marker id="y" markerWidth="12" markerHeight="12" refX="10" refY="6" orient="auto"><path d="M0,0 L12,6 L0,12 z" fill="#C98A12"/></marker></defs>'
    # fiber
    s += f'<rect x="40" y="90" width="1220" height="90" rx="45" fill="{BEIGE}"/>'
    s += f'<rect x="40" y="118" width="1220" height="34" fill="#F7F1E3"/>'
    s += f'<text x="40" y="70" font-size="31" fill="{INK}">optical fiber: core n₁ inside cladding n₂ (Ch 2)</text>'
    rng = np.random.default_rng(3)
    for _ in range(70):
        x = rng.uniform(60, 1240); yy = rng.uniform(122, 148)
        s += f'<circle cx="{x:.0f}" cy="{yy:.0f}" r="3" fill="{SAND}"/>'
    # pulse
    s += f'<rect x="700" y="112" width="120" height="46" rx="10" fill="{YELLOW}"/>'
    s += f'<line x1="830" y1="135" x2="960" y2="135" stroke="#C98A12" stroke-width="5" marker-end="url(#y)"/>'
    s += f'<text x="810" y="215" font-size="31" fill="{INK}" text-anchor="middle">laser pulse, τ = 100 ns</text>'
    # backscatter arrows
    for x in (560, 420, 280):
        s += f'<line x1="{x+60}" y1="135" x2="{x-40}" y2="135" stroke="{GREEN}" stroke-width="4" marker-end="url(#g)" opacity=".9"/>'
    s += f'<text x="330" y="215" font-size="31" fill="{GREEN}" text-anchor="middle" font-weight="600">tiny echo returns (Rayleigh, Ch 3)</text>'
    # trace
    x0, y0, x1, y1 = 120, 300, 1240, 590
    s += f'<line x1="{x0}" y1="{y1}" x2="{x1}" y2="{y1}" stroke="{INK}" stroke-width="2"/>'
    s += f'<line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y1}" stroke="{INK}" stroke-width="2"/>'
    s += f'<text x="{x1}" y="{y1+34}" font-size="30" fill="{INK}" text-anchor="end">distance along the fiber, z = c·t / 2n</text>'
    s += f'<text x="{x0-14}" y="{y0+10}" font-size="30" fill="{INK}" text-anchor="end">dB</text>'
    pts = []
    for i in range(0, 1001):
        x = x0 + (x1 - x0 - 120) * i / 1000
        yy = y0 + 40 + i * 0.16
        if i > 420: yy += 22  # splice
        if 418 < i < 426: yy -= 0
        pts.append((x, yy))
    path = "M" + " L".join(f"{a:.1f},{b:.1f}" for a, b in pts)
    s += f'<path d="{path}" fill="none" stroke="{TURQ}" stroke-width="5"/>'
    ex = pts[-1][0]
    s += f'<line x1="{ex:.1f}" y1="{pts[-1][1]:.1f}" x2="{ex+10:.1f}" y2="{y0+20}" stroke="{TURQ}" stroke-width="5"/>'
    s += f'<line x1="{ex+10:.1f}" y1="{y0+20}" x2="{ex+24:.1f}" y2="{y1-6}" stroke="{TURQ}" stroke-width="5"/>'
    s += f'<text x="{ex+36:.1f}" y="{y0+70}" font-size="30" fill="{INK}">fiber end</text><text x="{ex+36:.1f}" y="{y0+98}" font-size="30" fill="{INK}">(Fresnel)</text>'
    sx = pts[421][0]
    s += f'<text x="{sx+10:.1f}" y="{pts[421][1]-34:.1f}" font-size="30" fill="{INK}">splice step (Ch 4–5)</text>'
    s += f'<text x="{x0+40}" y="{y1-24}" font-size="30" fill="{INK}">slope = 2 × attenuation (Ch 3)</text>'
    # disturbance marker
    dx = pts[720][0]
    s += f'<rect x="{dx-16:.1f}" y="{y0}" width="32" height="{y1-y0}" fill="{ERR}" opacity=".14"/>'
    s += f'<text x="{dx:.1f}" y="{y0-12}" font-size="30" fill="{ERR}" text-anchor="middle" font-weight="700">leak noise changes the echo here</text>'
    s += "</svg>"
    return s, W, H


# ---------------------------------------------------------------- scattering spectrum (slide 5)
def spectrum_svg():
    W, H = 1100, 560
    x0, x1, yb = 70, 1060, 430
    s = f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">'
    s += f'<line x1="{x0}" y1="{yb}" x2="{x1}" y2="{yb}" stroke="{INK}" stroke-width="2"/>'
    s += f'<text x="{x1}" y="{yb+90}" font-size="27" fill="{INK}" text-anchor="end">wavelength →  (not to scale)</text>'
    def bump(cx, w, h, color, op=1):
        pts = []
        for i in range(-60, 61):
            x = cx + w * i / 30
            yy = yb - h * math.exp(-(i / 22) ** 2)
            pts.append(f"{x:.1f},{yy:.1f}")
        return f'<polygon points="{x0},{yb} {" ".join(pts)} {x1},{yb}" fill="{color}" opacity="{op}"/>'.replace(f"{x0},{yb} ", f"{cx - 2*w:.1f},{yb} ").replace(f" {x1},{yb}", f" {cx + 2*w:.1f},{yb}")
    s += bump(230, 55, 120, ERR, .85)     # anti-Stokes
    s += bump(870, 55, 190, BLUE, .9)     # Stokes
    s += bump(555, 6, 330, TURQ)          # Rayleigh
    s += bump(522, 4, 70, GREEN)          # Brillouin
    s += bump(588, 4, 70, GREEN)
    s += f'<text x="555" y="60" class="h" font-size="38" fill="{TURQ}" text-anchor="middle">Rayleigh</text>'
    s += f'<text x="555" y="94" font-size="28" fill="{INK}" text-anchor="middle">sound &amp; vibration → DAS</text>'
    s += f'<text x="606" y="318" font-size="28" fill="{GREEN}" font-weight="700">Brillouin</text>'
    s += f'<text x="606" y="348" font-size="27" fill="{INK}">strain</text>'
    s += f'<text x="230" y="250" class="h" font-size="34" fill="{ERR}" text-anchor="middle">anti-Stokes Raman</text>'
    s += f'<text x="230" y="284" font-size="27" fill="{INK}" text-anchor="middle">grows with temperature → DTS</text>'
    s += f'<text x="870" y="180" class="h" font-size="34" fill="#2C7FA0" text-anchor="middle">Stokes Raman</text>'
    s += f'<text x="870" y="214" font-size="27" fill="{INK}" text-anchor="middle">reference band</text>'
    s += f'<text x="230" y="{yb+40}" font-size="27" fill="{INK}" text-anchor="middle">~1450 nm</text>'
    s += f'<text x="555" y="{yb+40}" font-size="27" fill="{INK}" text-anchor="middle">1550 nm laser</text>'
    s += f'<text x="870" y="{yb+40}" font-size="27" fill="{INK}" text-anchor="middle">~1660 nm</text>'
    s += "</svg>"
    return s, W, H


# ---------------------------------------------------------------- DAS waterfall (slides 7, 9)
def waterfall_png():
    nz, nt = 600, 360            # 0-50 km, 0-60 s
    rng = np.random.default_rng(11)
    z = np.linspace(0, 50, nz)[None, :]
    t = np.linspace(0, 60, nt)[:, None]
    a = 0.08 + 0.05 * rng.random((nt, nz))
    a += 0.10 * np.exp(-((z - 47) / 2.5) ** 2) * rng.random((nt, nz))           # wind near the end
    leak = (t > 18) * np.exp(-((z - 37.4) / 0.12) ** 2) * (0.75 + 0.2 * rng.random((nt, nz)))
    a += leak
    thump = (np.sin(2 * np.pi * t / 2.6) > 0.82) * (t > 6) * (t < 50)
    a += 0.6 * thump * np.exp(-((z - 12.2) / 0.18) ** 2)                        # excavator
    zc = 21 + (t / 60) * 9                                                       # vehicle 21->30 km
    a += 0.45 * np.exp(-((z - zc) / 0.15) ** 2)
    a = np.clip(a, 0, 1)
    stops = [(0, hexrgb("#0B3B40")), (0.25, hexrgb(TURQ)), (0.5, hexrgb(GREEN)), (0.75, hexrgb(YELLOW)), (1, (255, 255, 255))]
    rgb = np.zeros(a.shape + (3,))
    for (p0, c0), (p1, c1) in zip(stops, stops[1:]):
        m = (a >= p0) & (a <= p1)
        f = ((a - p0) / (p1 - p0))[..., None]
        rgb = np.where(m[..., None], np.array(c0) + f * (np.array(c1) - np.array(c0)), rgb)
    img = Image.fromarray(rgb.astype(np.uint8)).resize((1200, 600), Image.NEAREST)
    W, H = 1400, 760
    px0, py0, pw, ph = 110, 40, 1200, 600
    X = lambda km: px0 + km / 50 * pw
    s = f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">'
    s += f'<image href="{png_data(img)}" x="{px0}" y="{py0}" width="{pw}" height="{ph}"/>'
    for km in range(0, 51, 10):
        s += f'<text x="{X(km):.0f}" y="{py0+ph+34}" font-size="30" fill="{INK}" text-anchor="middle">{km}</text>'
    for sec in range(0, 61, 20):
        yy = py0 + sec / 60 * ph
        s += f'<text x="{px0-14}" y="{yy+8:.0f}" font-size="30" fill="{INK}" text-anchor="end">{sec}</text>'
    s += f'<text x="{px0+pw/2}" y="{py0+ph+72}" font-size="30" fill="{INK}" text-anchor="middle">distance along the pipeline (km)</text>'
    s += f'<text x="30" y="{py0+ph/2}" font-size="30" fill="{INK}" text-anchor="middle" transform="rotate(-90 30 {py0+ph/2})">time (s)</text>'
    # annotations
    s += f'<rect x="{X(37.4)-26:.0f}" y="{py0+ph*18/60:.0f}" width="52" height="{ph*42/60:.0f}" fill="none" stroke="{ERR}" stroke-width="5" rx="6"/>'
    s += f'<rect x="{X(37.4)-190:.0f}" y="{py0+ph*0.16-44:.0f}" width="380" height="50" rx="8" fill="{ERR}"/>'
    s += f'<text x="{X(37.4):.0f}" y="{py0+ph*0.16-12:.0f}" font-size="29" fill="#fff" text-anchor="middle" font-weight="700">LEAK · km 37.42 ± 10 m</text>'
    s += f'<text x="{X(12.2):.0f}" y="{py0+ph-16}" font-size="28" fill="#fff" text-anchor="middle" font-weight="600">excavator: rhythmic</text>'
    s += f'<text x="{X(27):.0f}" y="{py0+36}" font-size="28" fill="#fff" text-anchor="middle" font-weight="600">vehicle: moving</text>'
    s += "</svg>"
    return s, W, H


# ---------------------------------------------------------------- Saudi map (slide 2)
# Simplified outline (lon, lat), redrawn for this deck; not survey-accurate.
KSA = [(34.96, 29.36), (36.07, 29.19), (36.50, 29.50), (36.74, 29.87), (37.50, 30.00), (37.67, 30.34), (38.00, 30.50),
       (37.00, 31.50), (39.20, 32.15), (40.40, 31.95), (41.89, 31.19), (44.71, 29.18), (46.57, 29.10), (47.46, 29.00),
       (47.71, 28.53), (48.42, 28.55), (48.81, 27.69), (49.30, 27.20), (49.66, 27.00), (50.16, 26.64), (50.21, 26.28),
       (50.11, 25.94), (50.24, 25.61), (50.53, 25.33), (50.81, 24.75), (51.11, 24.56), (51.39, 24.63), (51.58, 24.25),
       (51.62, 24.01), (52.00, 23.00), (55.00, 22.50), (55.67, 22.00), (55.00, 20.00), (52.00, 19.00), (49.12, 18.62),
       (48.18, 18.17), (47.47, 17.12), (46.75, 17.28), (46.37, 17.23), (45.40, 17.33), (44.06, 17.41), (43.38, 17.58),
       (43.12, 17.09), (43.22, 16.67), (42.78, 16.35), (42.55, 16.89), (42.27, 17.47), (41.75, 17.83), (41.22, 18.67),
       (40.93, 19.49), (40.25, 20.17), (39.80, 20.34), (39.14, 21.29), (39.02, 21.99), (39.07, 22.58), (38.49, 23.69),
       (38.02, 24.08), (37.48, 24.29), (37.15, 24.86), (36.93, 25.60), (36.64, 25.83), (36.25, 26.57), (35.64, 27.38),
       (35.13, 28.06), (34.63, 28.06), (34.79, 28.61), (34.83, 28.96)]
ROUTE = [(49.67, 25.94), (48.5, 25.55), (47.2, 25.05), (46.2, 24.85), (45.2, 24.6), (44.39, 24.50), (43.6, 24.2),
         (42.92, 23.92), (41.8, 23.9), (40.6, 24.0), (39.4, 24.1), (38.06, 24.09)]


def map_svg():
    k, c = 62, math.cos(math.radians(24))
    ox, oy = 40, 30
    P = lambda lon, lat: (ox + (lon - 34.3) * k * c, oy + (32.6 - lat) * k)
    W, H = int(P(56.2, 0)[0]) + 40, int(P(0, 15.8)[1]) + 20
    s = f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">'
    pts = " ".join(f"{P(*p)[0]:.1f},{P(*p)[1]:.1f}" for p in KSA)
    s += f'<polygon points="{pts}" fill="{BEIGE}" stroke="{SAND}" stroke-width="3" stroke-linejoin="round"/>'
    # seas
    for t, lon, lat, rot in (("Red Sea", 37.2, 21.6, -58), ("Arabian Gulf", 51.6, 27.2, 0)):
        x, y = P(lon, lat)
        s += f'<text x="{x:.0f}" y="{y:.0f}" font-size="36" fill="{BLUE}" font-style="italic" text-anchor="middle" transform="rotate({rot} {x:.0f} {y:.0f})">{t}</text>'
    # route
    rp = [P(*p) for p in ROUTE]
    s += '<polyline points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in rp) + f'" fill="none" stroke="{TURQ}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>'
    # 11 stations evenly spaced along the polyline
    seg = [math.dist(a, b) for a, b in zip(rp, rp[1:])]
    total = sum(seg)
    def at(d):
        for (a, b), L in zip(zip(rp, rp[1:]), seg):
            if d <= L: return (a[0] + (b[0] - a[0]) * d / L, a[1] + (b[1] - a[1]) * d / L)
            d -= L
        return rp[-1]
    for i in range(11):
        x, y = at(total * i / 10)
        o = []
        for j in range(8):
            a = math.radians(22.5 + 45 * j)
            o.append(f"{x + 15*math.cos(a):.1f},{y + 15*math.sin(a):.1f}")
        s += f'<polygon points="{" ".join(o)}" fill="{YELLOW}" stroke="#fff" stroke-width="3"/>'
    # places
    for name, lon, lat, dx, dy, anchor, cls, col, size in (
            ("Abqaiq", 49.67, 25.94, 10, 52, "start", "h", TURQ, 38), ("Yanbu", 38.06, 24.09, -6, 56, "middle", "h", TURQ, 38),
            ("Dawadmi", 44.39, 24.50, 0, -34, "middle", "", INK, 34), ("Afif", 42.92, 23.92, 0, 56, "middle", "", INK, 34),
            ("Riyadh", 46.72, 24.69, 14, 44, "start", "", "#5F6B6D", 30)):
        x, y = P(lon, lat)
        if name == "Riyadh":
            s += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" fill="{col}"/>'
        s += f'<text x="{x+dx:.1f}" y="{y+dy:.1f}" class="{cls}" font-size="{size}" fill="{col}" text-anchor="{anchor}">{name}</text>'
    x, y = P(43.65, 24.2)
    s += f'<text x="{x:.0f}" y="{y+128:.0f}" font-size="30" fill="{ERR}" text-anchor="middle" font-weight="700">pump stations hit by drones, 2019</text>'
    # legend
    lx, ly = 40, P(0, 17.25)[1]
    s += f'<line x1="{lx}" y1="{ly}" x2="{lx+60}" y2="{ly}" stroke="{TURQ}" stroke-width="12" stroke-linecap="round"/>'
    s += f'<text x="{lx+80}" y="{ly+9}" font-size="28" fill="{INK}">East–West line (approx.)</text>'
    o = " ".join(f"{lx+30 + 14*math.cos(math.radians(22.5+45*j)):.1f},{ly+50 + 14*math.sin(math.radians(22.5+45*j)):.1f}" for j in range(8))
    s += f'<polygon points="{o}" fill="{YELLOW}" stroke="#fff" stroke-width="3"/>'
    s += f'<text x="{lx+80}" y="{ly+59}" font-size="28" fill="{INK}">pump station (11)</text>'
    s += "</svg>"
    return s, W, H


# ---------------------------------------------------------------- TTRA map (slide 2)
# Approximate positions; route drawn schematically along the Taif -> Al Baha highlands.
def ttra_map_svg():
    k, c = 300, math.cos(math.radians(21))
    lon0, lat1 = 38.75, 22.25
    P = lambda lon, lat: (30 + (lon - lon0) * k * c, 30 + (lat1 - lat) * k)
    W, H = int(P(43.15, 0)[0]) + 30, int(P(0, 19.55)[1]) + 20
    s = f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">'
    coast = [(38.95, 22.6), (39.10, 22.40), (39.13, 21.90), (39.17, 21.50), (39.30, 21.10), (39.50, 20.75),
             (39.75, 20.40), (40.05, 20.05), (40.35, 19.70), (40.60, 19.30)]
    land = coast + [(44, 19.3), (44, 22.6)]
    s += f'<rect width="{W}" height="{H}" fill="#E7F2F6"/>'
    s += '<polygon points="' + " ".join(f"{P(*p)[0]:.1f},{P(*p)[1]:.1f}" for p in land) + f'" fill="{BEIGE}" stroke="{SAND}" stroke-width="3"/>'
    x, y = P(38.98, 20.9)
    s += f'<text x="{x:.0f}" y="{y:.0f}" font-size="38" fill="{BLUE}" font-style="italic" text-anchor="middle" transform="rotate(-62 {x:.0f} {y:.0f})">Red Sea</text>'
    # supply: Shoaiba -> Arafat -> Taif (existing transmission, dashed)
    sup = [P(39.53, 20.68), P(39.98, 21.35), P(40.42, 21.27)]
    s += '<polyline points="' + " ".join(f"{a:.1f},{b:.1f}" for a, b in sup) + f'" fill="none" stroke="{BLUE}" stroke-width="7" stroke-dasharray="14 10"/>'
    # other TTRA branches (not part of the case study's DAS scope)
    for br in ([(40.42, 21.27), (41.0, 21.25), (41.63, 21.21), (42.20, 21.24), (42.86, 21.26)],
               [(41.63, 21.21), (41.85, 21.55), (42.05, 21.92)]):
        s += '<polyline points="' + " ".join(f"{P(*p)[0]:.1f},{P(*p)[1]:.1f}" for p in br) + f'" fill="none" stroke="#B9AE98" stroke-width="7" stroke-dasharray="4 10" stroke-linecap="round"/>'
    # monitored line: Taif -> Abu Raka (new 40-in) -> Al Baha (existing)
    new = [(40.42, 21.27), (40.50, 21.10), (40.62, 20.95)]
    old = [(40.62, 20.95), (40.80, 20.72), (41.02, 20.45), (41.28, 20.16), (41.47, 20.01)]
    s += '<polyline points="' + " ".join(f"{P(*p)[0]:.1f},{P(*p)[1]:.1f}" for p in new) + f'" fill="none" stroke="{GREEN}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>'
    s += '<polyline points="' + " ".join(f"{P(*p)[0]:.1f},{P(*p)[1]:.1f}" for p in old) + f'" fill="none" stroke="{TURQ}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>'
    def dot(lon, lat, r=11, fill=TURQ):
        x, y = P(lon, lat); return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="#fff" stroke-width="4"/>'
    for nm, lon, lat, dx, dy, anc, big, col in (
            ("Taif", 40.42, 21.27, -20, -18, "end", True, TURQ), ("Al Baha", 41.47, 20.01, 22, 12, "start", True, TURQ),
            ("Abu Raka (approx.)", 40.62, 20.95, -20, 12, "end", False, GREEN), ("Al Mandaq", 41.28, 20.16, 22, 6, "start", False, INK),
            ("Shoaiba desalination", 39.53, 20.68, 18, 40, "start", False, "#2C7FA0"), ("Jeddah", 39.17, 21.54, 18, 8, "start", False, "#5F6B6D"),
            ("Makkah", 39.83, 21.42, -16, 10, "end", False, "#5F6B6D"),
            ("Turubah", 41.63, 21.21, 0, -24, "middle", False, "#8A7F6A"), ("Ranyah", 42.86, 21.26, 0, -24, "middle", False, "#8A7F6A"),
            ("Al Khurmah", 42.05, 21.92, 0, -24, "middle", False, "#8A7F6A")):
        s += dot(lon, lat, 13 if big else 9, col if col not in ("#8A7F6A", "#5F6B6D") else "#B9AE98")
        x, y = P(lon, lat)
        cls = 'class="h" ' if big else ''
        s += f'<text x="{x+dx:.1f}" y="{y+dy:.1f}" {cls}font-size="{44 if big else 30}" fill="{col}" text-anchor="{anc}">{nm}</text>'
    # legend
    lx, ly = 40, H - 150
    s += f'<rect x="{lx-16}" y="{ly-34}" width="720" height="176" rx="12" fill="#fff" opacity=".82"/>'
    rows = [(GREEN, "", "new 40-in section, Taif → Abu Raka"), (TURQ, "", "existing line, Abu Raka → Al Baha"),
            (BLUE, "14 10", "supply from Shoaiba via Arafat"), ("#B9AE98", "4 10", "other TTRA branches (not in the case study)")]
    for i, (col, dash, t) in enumerate(rows):
        yy = ly + i * 38
        s += f'<line x1="{lx}" y1="{yy}" x2="{lx+56}" y2="{yy}" stroke="{col}" stroke-width="10" stroke-dasharray="{dash}" stroke-linecap="round"/>'
        s += f'<text x="{lx+72}" y="{yy+9}" font-size="27" fill="{INK}">{t}</text>'
    s += f'<text x="{W-24}" y="{H-24}" font-size="24" fill="#5F6B6D" text-anchor="end">positions approximate · monitored line ≈ 210 km</text>'
    s += "</svg>"
    return s, W, H


# ---------------------------------------------------------------- TTRA deployment schematic (slide 5)
def ttra_layout_svg():
    W, H = 1500, 560
    x0, x1, y = 70, 1430, 230
    xa = x0 + (x1 - x0) * 0.36                      # Abu Raka split (schematic)
    s = f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">'
    s += f'<line x1="{x0}" y1="{y}" x2="{xa}" y2="{y}" stroke="{GREEN}" stroke-width="22" stroke-linecap="round"/>'
    s += f'<line x1="{xa}" y1="{y}" x2="{x1}" y2="{y}" stroke="{TURQ}" stroke-width="22" stroke-linecap="round"/>'
    s += f'<line x1="{x0}" y1="{y+30}" x2="{x1}" y2="{y+30}" stroke="{YELLOW}" stroke-width="6" stroke-dasharray="2 0"/>'
    s += f'<text x="{W/2}" y="{y+278}" font-size="27" fill="#8A6A1E" text-anchor="middle">yellow line: one 72-fiber non-metallic cable in a duct beside the pipe</text>'
    for nm, xx, anc in (("Taif", x0, "start"), ("Abu Raka", xa, "middle"), ("Al Baha", x1, "end")):
        s += f'<text x="{xx}" y="{y-38}" class="h" font-size="36" fill="{TURQ}" text-anchor="{anc}">{nm}</text>'
    s += f'<text x="{(x0+xa)/2:.0f}" y="{y+70}" font-size="26" fill="{GREEN}" text-anchor="middle">new 40-in section</text>'
    s += f'<text x="{(xa+x1)/2:.0f}" y="{y-38}" font-size="26" fill="{TURQ}" text-anchor="middle">existing line</text>'
    # 4 substations, evenly spaced (schematic: real positions not published)
    subs = [x0 + (x1 - x0) * f for f in (0.03, 0.36, 0.66, 0.97)]
    units = [1, 2, 2, 1]
    for i, (sx, n) in enumerate(zip(subs, units)):
        sy = y + 150
        s += f'<line x1="{sx:.0f}" y1="{y+30}" x2="{sx:.0f}" y2="{sy-40}" stroke="#5F6B6D" stroke-width="3" stroke-dasharray="6 6"/>'
        o = " ".join(f"{sx + 38*math.cos(math.radians(22.5+45*j)):.1f},{sy + 38*math.sin(math.radians(22.5+45*j)):.1f}" for j in range(8))
        s += f'<polygon points="{o}" fill="{TURQ}"/>'
        s += f'<text x="{sx:.0f}" y="{sy+10}" class="h" font-size="30" fill="#fff" text-anchor="middle">S{i+1}</text>'
    s += f'<text x="{W/2}" y="{y+235}" font-size="27" fill="{INK}" text-anchor="middle">4 substations hold 6 single-channel DAS units (50 km and 70 km ranges) in 19-inch cabinets · exact split not published</text>'
    # control centre
    s += f'<rect x="{W/2-260}" y="18" width="520" height="70" rx="14" fill="{BEIGE}"/>'
    s += f'<text x="{W/2}" y="62" font-size="28" fill="{TURQ}" text-anchor="middle" font-weight="700">Control centre · 2 servers → SCADA (Modbus TCP/IP)</text>'
    s += f'<line x1="{W/2}" y1="88" x2="{W/2}" y2="{y-70}" stroke="{ERR}" stroke-width="3" stroke-dasharray="8 6"/>'
    s += f'<text x="{W/2+12}" y="{(88+y-70)/2+10:.0f}" font-size="24" fill="{ERR}">alarms: type · time · location</text>'
    s += "</svg>"
    return s, W, H


if __name__ == "__main__":
    render_svg("ttra_map.png", *ttra_map_svg(), scale=2)
    render_svg("ttra_layout.png", *ttra_layout_svg(), scale=2)
    render_svg("ksa_map.png", *map_svg(), scale=2)
    make_matrix()
    make_matrix(color=BEIGE, name="matrix_beige.png")
    for name, (svg, w, h) in {
        "route.png": route_svg(False),
        "route_coverage.png": route_svg(True),
        "cross_section.png": section_svg(),
        "pulse_echo.png": pulse_svg(),
        "spectrum.png": spectrum_svg(),
        "waterfall.png": waterfall_png(),
    }.items():
        render_svg(name, svg, w, h, scale=2)
    im = Image.open(OUT / "cross_section.png")
    im.crop((0, int(im.height * 0.292), im.width, im.height)).save(OUT / "cross_section_crop.png")
    # shrink logos to a sensible size
    for f in ("logo_primary.png", "logo_negative.png"):
        im = Image.open(OUT / f)
        if im.width > 1600:
            im.thumbnail((1600, 1600), Image.LANCZOS); im.save(OUT / f)
