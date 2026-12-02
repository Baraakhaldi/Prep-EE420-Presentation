"""Builds Pipeline_Leak_Detection.pptx in the KFUPM brand (python-pptx)."""
import math, pathlib, re, shutil, zipfile
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.chart.data import XyChartData, CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION, XL_MARKER_STYLE, XL_TICK_LABEL_POSITION
from pptx.oxml.ns import qn
from lxml import etree

ROOT = pathlib.Path(__file__).resolve().parent.parent
A = ROOT / "assets"
OUT = ROOT / "Pipeline_Leak_Detection.pptx"
DEMO = "../Demos/3d_trench.html"

# ---------------------------------------------------------------- brand
def rgb(h): return RGBColor.from_string(h)
TURQ, GREEN, BEIGE, SAND, YELLOW, BLUE = "115F66", "009767", "ECE0C7", "AA8C6D", "F0BA4F", "71B8D4"
GRAY, ERR, INK, MUTED, WHITE, SOFT = "ADACAD", "DE5E5E", "1E2A2B", "5F6B6D", "FFFFFF", "F6F1E6"
HEAD, HEAD_BLACK = "KFUPM", "KFUPM Black"
BODY, BODY_SB, BODY_M = "IBM Plex Sans Arabic", "IBM Plex Sans Arabic SemiBold", "IBM Plex Sans Arabic Medium"
SKEW = math.tan(math.radians(5))
SW, SH = 13.333, 7.5
M = 0.6

STYLES = {
    "kicker": dict(font=BODY_SB, size=12, color=GREEN, spc=150),
    "title": dict(font=HEAD, size=32, color=TURQ, bold=True),
    "h2": dict(font=HEAD, size=20, color=TURQ, bold=True),
    "h3": dict(font=BODY_SB, size=16, color=TURQ),
    "formula": dict(font=HEAD, size=20, color=TURQ, bold=True),
    "body": dict(font=BODY, size=15, color=INK),
    "bodyb": dict(font=BODY_SB, size=15, color=INK),
    "small": dict(font=BODY, size=12, color=MUTED),
    "cap": dict(font=BODY, size=10, color=MUTED),
    "stat": dict(font=HEAD, size=36, color=TURQ, bold=True),
    "statlbl": dict(font=BODY, size=13, color=INK),
}

prs = Presentation()
prs.slide_width, prs.slide_height = Inches(SW), Inches(SH)
BLANK = prs.slide_layouts[6]


def _style_run(run, st):
    f = run.font
    f.name = st.get("font", BODY)
    f.size = Pt(st.get("size", 15))
    f.bold = st.get("bold", False)
    f.italic = st.get("italic", False)
    f.color.rgb = rgb(st.get("color", INK))
    if st.get("spc"):
        run._r.get_or_add_rPr().set("spc", str(st["spc"]))


def text(slide, x, y, w, h, content, style="body", align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP,
         after=None, line=None, name=None, **over):
    """content: str (\n = new paragraph) or list of paragraphs; a paragraph is a str or a list of (text, overrides)."""
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    if name: tb.name = name
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = anchor
    base = dict(STYLES[style]); base.update(over)
    paras = content.split("\n") if isinstance(content, str) else content
    for i, para in enumerate(paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        if after is not None: p.space_after = Pt(after)
        if line is not None: p.line_spacing = line
        runs = [(para, {})] if isinstance(para, str) else para
        for t, o in runs:
            for k, piece in enumerate(re.split(r"_\{([^}]*)\}", t)):
                if not piece: continue
                r = p.add_run(); r.text = piece
                st = dict(base); st.update(o)
                _style_run(r, st)
                if k % 2: r._r.get_or_add_rPr().set("baseline", "-25000")
    return tb


def box(slide, x, y, w, h, fill=None, line=None, shape=MSO_SHAPE.RECTANGLE, name=None, lw=1.25):
    s = slide.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    if name: s.name = name
    s.shadow.inherit = False
    if fill: s.fill.solid(); s.fill.fore_color.rgb = rgb(fill)
    else: s.fill.background()
    if line: s.line.color.rgb = rgb(line); s.line.width = Pt(lw)
    else: s.line.fill.background()
    return s


def fast(slide, x, y, w, h, fill, name=None):
    """FAST container: 5-degree skewed parallelogram."""
    s = box(slide, x, y, w, h, fill, shape=MSO_SHAPE.PARALLELOGRAM, name=name)
    s.adjustments[0] = (h * SKEW) / min(w, h)
    return s


def tagw(label, size=11): return 0.3 + 0.095 * len(label) * size / 11


def tag(slide, x, y, label, fill=BEIGE, color=TURQ, size=11, w=None):
    w = w or tagw(label, size)
    s = fast(slide, x, y, w, 0.3, fill, name=f"tag {label}")
    tf = s.text_frame
    tf.margin_left = tf.margin_right = Inches(0.04); tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    r = p.add_run(); r.text = label
    _style_run(r, dict(font=BODY_SB, size=size, color=color))
    return s


def octa(slide, x, y, d, label, fill=TURQ, color=WHITE, size=14):
    s = box(slide, x, y, d, d, fill, shape=MSO_SHAPE.OCTAGON, name=f"badge {label}")
    s.adjustments[0] = 0.2929
    tf = s.text_frame
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    r = p.add_run(); r.text = label
    _style_run(r, dict(font=HEAD, size=size, color=color, bold=True))
    return s


def pic(slide, path, x, y, w=None, h=None, skew=False, name=None):
    kw = {}
    if w: kw["width"] = Inches(w)
    if h: kw["height"] = Inches(h)
    p = slide.shapes.add_picture(str(path), Inches(x), Inches(y), **kw)
    if name: p.name = name
    if skew:
        geom = p._element.spPr.find(qn("a:prstGeom"))
        geom.set("prst", "parallelogram")
        av = geom.find(qn("a:avLst"))
        if av is None: av = etree.SubElement(geom, qn("a:avLst"))
        hh, ww = p.height, p.width
        gd = etree.SubElement(av, qn("a:gd")); gd.set("name", "adj")
        gd.set("fmla", f"val {int(hh * SKEW / min(hh, ww) * 100000)}")
    return p


def arrow(slide, x1, y1, x2, y2, color=MUTED, w=1.75, dash=False):
    c = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    c.line.color.rgb = rgb(color); c.line.width = Pt(w)
    ln = c.line._get_or_add_ln()
    if dash:
        pd = etree.SubElement(ln, qn("a:prstDash")); pd.set("val", "dash")
    te = etree.SubElement(ln, qn("a:tailEnd")); te.set("type", "triangle"); te.set("w", "med"); te.set("len", "med")
    return c


PH = ROOT.parent / "Photos"


def crop_to(src, w, h, fx=0.5, fy=0.5):
    """Center-crop a photo to the w:h aspect (inches) so it is never stretched; returns a JPG path."""
    from PIL import Image
    im = Image.open(src).convert("RGB")
    W, H = im.size
    t = w / h
    if W / H > t:
        nw = int(H * t); x0 = int((W - nw) * fx); box_ = (x0, 0, x0 + nw, H)
    else:
        nh = int(W / t); y0 = int((H - nh) * fy); box_ = (0, y0, W, y0 + nh)
    out = A / "_crop" / f"{pathlib.Path(src).stem[:40]}_{w:.2f}x{h:.2f}.jpg"
    out.parent.mkdir(exist_ok=True)
    im.crop(box_).save(out, quality=92)
    return out


ICN = A / "icons"


def icon(slide, name, x, y, d, color="turq"):
    return pic(slide, ICN / f"{name}_{color}.png", x, y, w=d, h=d, name=f"icon {name}")


def badge(slide, name, x, y, d, fill=TURQ):
    """White line icon inside an octagon, the brand's icon container."""
    o = box(slide, x, y, d, d, fill, shape=MSO_SHAPE.OCTAGON, name=f"badge {name}")
    o.adjustments[0] = 0.2929
    pad = d * 0.13
    icon(slide, name, x + pad, y + pad, d - 2 * pad, "white")


def card(slide, x, y, w, h, fill=SOFT):
    b = box(slide, x, y, w, h, fill, shape=MSO_SHAPE.ROUNDED_RECTANGLE, name="card")
    b.adjustments[0] = 0.14 / min(w, h)
    return b


def card_head(slide, x, y, w, ico, title, fill=TURQ, size=17):
    badge(slide, ico, x, y, 0.44, fill)
    text(slide, x + 0.58, y + 0.03, w - 0.58, 0.4, title, "h3", size=size)


def notes(slide, t):
    slide.notes_slide.notes_text_frame.text = t


def frame(slide, n, kicker, title, dark=False):
    """Kicker + title + footer (number, course line, logo)."""
    bg = slide.background.fill; bg.solid(); bg.fore_color.rgb = rgb(TURQ if dark else WHITE)
    text(slide, M, 0.42, 9, 0.3, kicker.upper(), "kicker", color=(BEIGE if dark else GREEN), name="kicker")
    text(slide, M, 0.7, 12.1, 0.75, title, "title", color=(WHITE if dark else TURQ), name="title")
    text(slide, M, 6.98, 6, 0.3, [[(f"{n:02d}", dict(font=BODY_SB, color=(BEIGE if dark else TURQ))),
                                   ("   EE 420 · Pipeline Leak Detection · Baraa", {})]], "cap",
         color=(BEIGE if dark else MUTED), name="footer")
    lw = 1.6
    pic(slide, A / ("logo_negative.png" if dark else "logo_primary.png"), SW - M - lw, 6.96, w=lw, name="KFUPM logo")


def new(): return prs.slides.add_slide(BLANK)


def stat(slide, x, y, w, value, label, vcolor=TURQ, lcolor=INK, vsize=36, ico=None, side=False, ifill=TURQ):
    if ico and side:
        badge(slide, ico, x, y + 0.07, 0.52, ifill); x += 0.68; w -= 0.68
    elif ico:
        badge(slide, ico, x, y, 0.5, ifill); y += 0.62
    text(slide, x, y, w, 0.62, value, "stat", color=vcolor, size=vsize)
    text(slide, x, y + 0.66, w, 0.6, label, "statlbl", color=lcolor)




# ---------------------------------------------------------------- numbers
C, NG = 3e8, 1.468
q, kB, T = 1.602e-19, 1.381e-23, 300
P_rx = 10 ** (-65 / 10) * 1e-3            # W
R, Mg, x_exc, Id, B, RL = 0.9, 10, 0.7, 1e-9, 10e6, 50e3
F = Mg ** x_exc
Ip = R * P_rx
sig = (Mg * Ip) ** 2
shot = 2 * q * (Ip + Id) * Mg ** 2 * F * B
therm = 4 * kB * T * B / RL
SNR = sig / (shot + therm)
NUM = dict(res100=C * 100e-9 / (2 * NG), z250=C * 250e-6 / (2 * NG) / 1e3, T55=2 * NG * 55e3 / C * 1e6,
           rate55=C / (2 * NG * 55e3) / 1e3, f55=C / (4 * NG * 55e3) / 1e3, L5k=C / (4 * NG * 5e3) / 1e3)
print({k: round(v, 3) for k, v in NUM.items()})
print(f"Ip={Ip:.3e} MIp={Mg*Ip:.3e} shot={shot:.3e} therm={therm:.3e} SNR={SNR:.2f} ({10*math.log10(SNR):.1f} dB) F={F:.2f}")

# ================================================================ 1 · TITLE
s = new()
bg = s.background.fill; bg.solid(); bg.fore_color.rgb = rgb(TURQ)
pic(s, A / "matrix_green.png", 6.35, 2.35, h=5.15, name="FAST matrix")
pic(s, crop_to(PH / "images.jpg", 5.6, 3.3, fy=0.6), 7.2, 0.95, w=5.6, h=3.3, skew=True, name="title photo in FAST container")
pic(s, A / "logo_negative.png", M, 0.55, w=2.3, name="KFUPM logo")
text(s, M, 2.05, 6.2, 0.3, "EE 420 · OPTICAL FIBER COMMUNICATIONS · TERM PROJECT", "kicker", color=BEIGE)
text(s, M, 2.45, 6.4, 2.3, "Turning a 1,200 km Pipeline into Its Own Sensor", "title",
     font=HEAD_BLACK, size=44, bold=False, color=WHITE, line=0.95)
text(s, M, 4.75, 6.0, 0.8, "Fiber-optic leak detection: a case study on Saudi Arabia’s East–West crude line",
     "body", size=18, color=BEIGE)
text(s, M, 6.15, 6, 0.32, "Baraa · <ID>", "bodyb", color=WHITE, size=15)
text(s, M, 6.5, 6, 0.3, "Instructor: <Instructor> · Term 261", "small", color=BEIGE)
notes(s, "0:15. Good afternoon. My topic is pipeline leak detection, but I want to show it as a real case: "
         "how one spare optical fiber can turn Saudi Arabia’s 1,200 km East–West crude line into its own sensor, "
         "using exactly what we studied in EE 420.")

# ================================================================ 2 · PIPELINE
s = new(); frame(s, 2, "The case", "Saudi Arabia’s East–West Crude Oil Pipeline")
tag(s, 10.95, 0.47, "REAL · CITED", fill=GREEN, color=WHITE, w=1.75)
pic(s, A / "ksa_map.png", M, 1.5, h=5.25, name="Saudi map with route")
cells = [("~1,200 km", "Abqaiq → Yanbu, across the Kingdom", "ruler"), ("48 in", "original crude line, 11 pump stations as built", "diameter"),
         ("5–7 M", "barrels per day (nameplate ~5 M, up to ~7 M)", "drop"), ("Hormuz", "the route that bypasses the Strait of Hormuz", "route")]
for i, (v, l, ic) in enumerate(cells):
    stat(s, 7.75 + (i % 2) * 2.55, 1.55 + (i // 2) * 2.05, 2.4, v, l, vsize=32, ico=ic)
text(s, 7.75, 5.85, 4.98, 0.9, "Sources: Wikipedia & GEM wiki (route, length); US Minerals Yearbook 1981 (48 in, 11 stations); "
     "Oxford Business Group & Al Jazeera 2026 (capacity); Dawn/Reuters 2019 (attack). Map redrawn and simplified.", "cap")
notes(s, "0:40. This is the East–West pipeline: about 1,200 km from Abqaiq in the Eastern Province to Yanbu on the Red Sea. "
         "The original crude line is 48 inches and was built with 11 pumping stations. It carries around 5 million barrels a day, "
         "up to about 7 million, and it is the Kingdom’s route around the Strait of Hormuz. "
         "Pump stations near Dawadmi and Afif were hit by drones in 2019, so protecting this line matters.")

# ================================================================ 3 · PROBLEM
s = new(); frame(s, 3, "The problem", "Small leaks hide inside the flow balance")
# card A: how a line is watched today
card(s, M, 1.6, 6.1, 2.45)
card_head(s, M + 0.25, 1.78, 5.6, "gauge", "How a line is watched today")
for x_, lab in ((M + 0.25, "Station A\nflow in"), (M + 4.55, "Station B\nflow out")):
    box(s, x_, 2.45, 1.3, 0.66, TURQ, shape=MSO_SHAPE.ROUNDED_RECTANGLE).adjustments[0] = 0.18
    text(s, x_, 2.45, 1.3, 0.66, lab, "bodyb", size=12, color=WHITE, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
box(s, M + 1.55, 2.69, 3.0, 0.18, GRAY)
octa(s, M + 2.86, 2.6, 0.38, "?", fill=ERR, size=13)
text(s, M + 1.55, 3.05, 3.0, 0.3, "somewhere in ~110 km", "small", align=PP_ALIGN.CENTER, color=ERR)
text(s, M + 0.25, 3.42, 5.6, 0.6, "Meters at both ends are compared. A rupture shows fast; a small, steady leak hides "
     "inside the meter error.", "body", size=13)
# card B: how big a small leak is
card(s, M, 4.2, 6.1, 2.55)
card_head(s, M + 0.25, 4.38, 5.6, "drop", "Even 0.1% is a big leak at 5 M barrels/day")
cd = CategoryChartData(); cd.categories = ["1% of flow", "0.5% of flow", "0.1% of flow"]
cd.add_series("Leak at 5 M bbl/day", (50000, 25000, 5000))
ch = s.shapes.add_chart(XL_CHART_TYPE.BAR_CLUSTERED, Inches(M + 0.15), Inches(4.9), Inches(5.8), Inches(1.8), cd).chart
ch.has_legend = False; ch.has_title = False
ch.font.name = BODY; ch.font.size = Pt(12); ch.font.color.rgb = rgb(INK)
pl = ch.plots[0]; pl.gap_width = 55; pl.has_data_labels = True
pl.data_labels.number_format = '#,##0'; pl.data_labels.number_format_is_linked = False
pl.data_labels.position = XL_LABEL_POSITION.OUTSIDE_END
pl.series[0].format.fill.solid(); pl.series[0].format.fill.fore_color.rgb = rgb(TURQ)
va = ch.value_axis; va.visible = False; va.has_major_gridlines = False; va.maximum_scale = 70000
ch.category_axis.format.line.fill.background()
# threats as cards
icon(s, "warning", 7.2, 1.62, 0.4)
text(s, 7.72, 1.6, 5.0, 0.45, "What makes a line leak", "h2")
rows = [("images (22).jpg", "Corrosion", "internal and external, over decades in desert soil"),
        ("images (44).jpg", "Third-party digging", "excavators and trenching near the right-of-way"),
        ("hot-tapping-gun-twice.webp", "Theft and tampering", "illegal hot-taps drilled into the line"),
        ("images (29).jpg", "Attacks and spills", "drone strikes on pump stations (2019, 2026); crude ends in the sand")]
for i, (ph_, t_, d_) in enumerate(rows):
    y = 2.2 + i * 1.14
    card(s, 7.2, y, 5.53, 1.02)
    pic(s, crop_to(PH / ph_, 1.25, 0.82), 7.32, y + 0.1, w=1.25, h=0.82, skew=True, name=f"threat photo {t_}")
    text(s, 8.75, y + 0.12, 3.85, 0.35, t_, "h3")
    text(s, 8.75, y + 0.45, 3.85, 0.55, d_, "body", size=13)
notes(s, "0:40. Today, long lines are watched by flow-balance software: compare what goes in with what comes out. "
         "That catches ruptures, but a small steady leak hides inside the meter uncertainty, and it can only say the leak is between two stations, "
         "maybe 110 km apart. And at 5 million barrels a day, 0.1 percent is still 5,000 barrels a day. "
         "Leaks come from corrosion, digging, theft and, on this line, attacks. "
         "[Check before presenting: typical CPM sensitivity of ~1% of flow, API 1130.]")

# ================================================================ 4 · PRECEDENT
s = new(); frame(s, 4, "Real precedent", "It already works in Saudi Arabia")
cards = [("2018", "LAB", BLUE, "BAM lab study, Berlin",
          ["Leaks of 1–8 mm at 4–25 bar on a test pipe", "Leak noise mostly below 5 kHz", "Leaks down to 0.1% of flow detected"]),
         ("2020", "REAL", GREEN, "Aramco approves DFOS",
          ["Distributed fiber sensing (acoustic DAS + temperature DTS) approved for leak detection",
           "One unit reads up to 70 km; two units 140 km", "Also flags diggers near the line"]),
         ("2023", "REAL", GREEN, "Taif–Turubah water line",
          ["~210 km from Shoaiba desalination; 6 DAS units in 4 substations",
           "72-fiber cable in a duct at 2 o’clock, 15–30 cm from the pipe", "Alarms sent to SCADA"])]
cw, gap = 3.82, 0.32
for i, (yr, tg, tc, hd, pts) in enumerate(cards):
    x = M + i * (cw + gap)
    box(s, x, 1.75, cw, 4.2, SOFT, shape=MSO_SHAPE.ROUNDED_RECTANGLE).adjustments[0] = 0.05
    text(s, x + 0.3, 1.98, 2.2, 0.7, yr, "stat", font=HEAD_BLACK, bold=False, size=40, color=GREEN if tg == "REAL" else "2C7FA0")
    tag(s, x + 2.0, 2.13, tg, fill=tc, color=WHITE, w=0.85)
    badge(s, ["flask", "approved", "pipe"][i], x + cw - 0.85, 1.98, 0.55, fill=(GREEN if tg == "REAL" else "2C7FA0"))
    text(s, x + 0.3, 2.8, cw - 0.6, 0.75, hd, "h3", size=18)
    text(s, x + 0.3, 3.4, cw - 0.6, 2.5, [[("•  " + p_, {})] for p_ in pts], "body", size=15, after=8)
    if i < 2:
        arrow(s, x + cw + 0.03, 4.0, x + cw + gap - 0.03, 4.0, color=GREEN, w=2)
text(s, M, 6.2, 12.1, 0.35, "Sources: Sensors 2018, 18(9):2841 (BAM); AP Sensing news, Sep 2020 and case study, Oct 2023 (vendor sources).", "cap")
notes(s, "0:30. This isn’t science fiction. In 2018 a German lab showed fiber can hear leaks as small as 0.1 percent of flow. "
         "In 2020 Aramco approved distributed fiber sensing for pipeline leak detection, both acoustic and temperature. "
         "And a 210 km water line between Taif and Turubah already runs it: six units, the cable at 2 o’clock, 15 to 30 cm from the pipe. "
         "The Aramco details come from the vendor, so I treat them as vendor claims.")

# ================================================================ 5 · PHYSICS
s = new(); frame(s, 5, "The physics", "Light that echoes inside the glass")
pic(s, A / "pulse_echo.png", M, 1.6, w=6.8, name="pulse and echo")
pic(s, A / "spectrum.png", 7.55, 1.55, w=5.2, name="scattering spectrum")
fc = [("Where is it?", "z = c·t / 2n", "an echo at 250 µs → 25.5 km", "Ray optics"),
      ("How sharp?", "Δz = c·τ / 2n", "a 100 ns pulse → 10.2 m", "Ch 3 · OTDR"),
      ("What changes?", "Rayleigh → sound   Raman → heat", "the loss mechanism is the signal", "Ch 3 scattering")]
for i, (q_, f_, e_, ch_) in enumerate(fc):
    x = M + i * 4.12
    box(s, x, 4.95, 3.86, 1.75, SOFT, shape=MSO_SHAPE.ROUNDED_RECTANGLE).adjustments[0] = 0.06
    icon(s, ["pin", "target", "waves"][i], x + 0.25, 5.06, 0.32)
    text(s, x + 0.65, 5.08, 2.0, 0.3, q_, "bodyb", size=13, color=MUTED)
    tag(s, x + 3.86 - 0.25 - tagw(ch_), 5.08, ch_)
    text(s, x + 0.25, 5.45, 3.5, 0.5, f_, "formula", size=(20 if i < 2 else 16))
    text(s, x + 0.25, 6.05, 3.5, 0.5, e_, "body", size=14)
notes(s, "0:50. We fire a short laser pulse into the fiber. As it travels, tiny density variations in the glass scatter a little light back. "
         "That is Rayleigh scattering, the same loss we studied in Chapter 3; here the loss becomes the signal. "
         "The echo’s arrival time gives the position, z equals c t over 2n, because the light goes there and back. "
         "The pulse width sets the resolution: 100 nanoseconds gives about 10 metres. "
         "Sound shakes the fiber and changes the Rayleigh echo; temperature changes the Raman bands. "
         "That gives us an acoustic sensor, DAS, and a thermometer, DTS, on the same fiber.")

# ================================================================ 6 · INTERROGATOR
s = new(); frame(s, 6, "The system", "Every block of the interrogator is a chapter")
bw, bh, g = 2.3, 1.2, 0.35
top = [("DFB laser", "narrow linewidth, 1550 nm", "Ch 6–7"), ("Pulse modulator", "τ = 20–100 ns", "Δz = cτ/2n"),
       ("EDFA", "boosts the pulse", "Ch 10"), ("Circulator", "out → fiber, echo → receiver", "Ch 4–5")]
bot = [("SCADA alarm", "control room", "Operations"), ("DSP & classifier", "leak vs digger vs vehicle", "Signal proc."),
       ("ADC", "one sample per metre", "Sampling"), ("InGaAs APD", "≈ −65 dBm arrives", "Ch 8")]
yt, yb = 1.6, 3.65
TOPI = ['laser', 'pulse', 'amp', 'circulator']; BOTI = ['bell', 'chip', 'adc', 'photodiode']
for i, (t_, d_, c_) in enumerate(top):
    x = M + i * (bw + g)
    box(s, x, yt, bw, bh, TURQ, shape=MSO_SHAPE.ROUNDED_RECTANGLE).adjustments[0] = 0.12
    icon(s, TOPI[i], x + bw / 2 - 0.19, yt + 0.1, 0.38, "white")
    text(s, x + 0.1, yt + 0.52, bw - 0.2, 0.35, t_, "bodyb", size=15, color=WHITE, align=PP_ALIGN.CENTER)
    text(s, x + 0.1, yt + 0.85, bw - 0.2, 0.3, d_, "body", size=12, color=BEIGE, align=PP_ALIGN.CENTER)
    tag(s, x + bw / 2 - tagw(c_) / 2, yt + bh + 0.08, c_)
    if i < 3: arrow(s, x + bw + 0.04, yt + bh / 2, x + bw + g - 0.04, yt + bh / 2, color=TURQ, w=2)
for i, (t_, d_, c_) in enumerate(bot):
    x = M + i * (bw + g)
    box(s, x, yb, bw, bh, BEIGE, shape=MSO_SHAPE.ROUNDED_RECTANGLE).adjustments[0] = 0.12
    icon(s, BOTI[i], x + bw / 2 - 0.19, yb + 0.1, 0.38)
    text(s, x + 0.1, yb + 0.52, bw - 0.2, 0.35, t_, "bodyb", size=15, color=TURQ, align=PP_ALIGN.CENTER)
    text(s, x + 0.1, yb + 0.85, bw - 0.2, 0.3, d_, "body", size=12, color=INK, align=PP_ALIGN.CENTER)
    tag(s, x + bw / 2 - tagw(c_) / 2, yb + bh + 0.08, c_, fill=SOFT)
    if i > 0: arrow(s, x - 0.04, yb + bh / 2, x - g + 0.04, yb + bh / 2, color=SAND, w=2)
xc = M + 3 * (bw + g) + bw / 2
arrow(s, xc, yt + bh + 0.42, xc, yb - 0.04, color=GREEN, w=2)
text(s, xc + 0.08, yt + bh + 0.42, 1.0, 0.3, "echo", "small", color=GREEN)
fx = M + 4 * bw + 3 * g + 0.35
f = fast(s, fx, yt, SW - M - fx, yb + bh - yt, GREEN, name="sensing fiber")
icon(s, "fiber", fx + 0.3, yt + 0.25, 0.5, "white")
text(s, fx + 0.3, yt + 0.9, SW - M - fx - 0.45, 2.3, "Buried sensing fiber\n\nup to ~55 km per channel", "bodyb", size=14, color=WHITE)
arrow(s, M + 4 * bw + 3 * g + 0.04, yt + bh / 2, fx + 0.1, yt + bh / 2, color=GREEN, w=2)
for i, (v, l) in enumerate([("1550 nm", "lowest-loss window of silica fiber (Ch 3)"),
                            ("20 dBm", "probe pulse after the EDFA (Ch 10)"),
                            ("≈ 0.3 nW", "echo from 55 km reaching the APD (Ch 8)")]):
    stat(s, M + i * 2.95, 5.35, 2.75, v, l, vsize=28)
pic(s, crop_to(PH / "06-recording-computer-1024x829.jpg", 3.15, 1.22, fy=0.45), 9.55, 5.38, w=3.15, h=1.22, skew=True,
    name="real DAS interrogator photo")
text(s, 9.55, 6.6, 3.15, 0.3, "A real DAS interrogator (ASN OptoDAS)", "cap", align=PP_ALIGN.RIGHT)
notes(s, "0:50. This is the box in each pump station. A narrow-linewidth DFB laser, Chapter 7, makes coherent light at 1550 nm, "
         "the lowest-loss window from Chapter 3. A modulator cuts it into 100-nanosecond pulses. An EDFA, Chapter 10, boosts each pulse "
         "to about 20 dBm. A circulator sends it into the buried fiber and routes the weak echo to an InGaAs avalanche photodiode, Chapter 8. "
         "Only about 0.3 nanowatts comes back from 55 km, which is why we need both the amplifier and the APD. "
         "Then we digitize, classify the event and send an alarm to the control room.")

# ================================================================ 7 · LIVE DEMO
s = new(); frame(s, 7, "Live demo", "A leak at km 37.4, seen by the fiber")
bg = s.background.fill; bg.solid(); bg.fore_color.rgb = rgb(BEIGE)
pic(s, A / "waterfall.png", M, 1.65, w=7.35, skew=True, name="DAS waterfall still")
text(s, M, 5.75, 7.3, 0.6, "Still frame of the control-room “waterfall”: distance across, time down, brightness = vibration. "
     "Leak, excavator and vehicle each leave a different shape.", "small", color=INK)
steps = [("1", "Trigger the leak", "Press L in the 3D trench: the pipe cracks and the jet makes noise."),
         ("2", "The fiber hears it", "Sound reaches the cable; the echo from that metre starts to change."),
         ("3", "The system decides", "Fixed + continuous = leak. Alarm: km 37.42 ± 10 m, sent to SCADA.")]
for i, (n_, t_, d_) in enumerate(steps):
    y = 1.75 + i * 1.12
    octa(s, 8.35, y, 0.58, n_)
    text(s, 9.1, y - 0.03, 3.6, 0.35, t_, "bodyb", size=16, color=TURQ)
    text(s, 9.1, y + 0.32, 3.6, 0.75, d_, "body", size=14)
btn = fast(s, 8.35, 5.25, 4.35, 0.75, GREEN, name="Open live demo button")
btn.click_action.hyperlink.address = DEMO
tf = btn.text_frame; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
r = p.add_run(); r.text = "▶  Open the live demo"; _style_run(r, dict(font=HEAD, size=18, color=WHITE, bold=True))
text(s, 8.35, 6.1, 4.35, 0.3, "Demos/3d_trench.html · works offline", "cap", align=PP_ALIGN.CENTER)
notes(s, "1:15. [Click the button.] Here is the trench: the 48-inch pipe and our cable at 2 o’clock. I press L. "
         "The pipe cracks, the jet makes noise, and the sound spreads through the soil to the cable. "
         "On the waterfall below, distance is across and time is down. A leak is a bright line that stays in one place. "
         "Compare it with the excavator, which thumps rhythmically, and a truck, which moves. "
         "The classifier says leak, at kilometre 37.42 plus or minus 10 metres, and the alarm goes to SCADA. [Return to slides.]")

# ================================================================ 8 · CASE DESIGN
s = new(); frame(s, 8, "Case design", "One interrogator in every pump station")
tag(s, 10.75, 0.47, "CASE DESIGN", fill=YELLOW, color=INK, w=1.95)
pic(s, A / "route_coverage.png", M, 1.6, w=7.5, name="coverage schematic")
tiles = [("~11", "interrogators for the whole line, one per pump station", "server"),
         ("~55 km", "of fiber per channel, read in both directions", "ruler"),
         ("10 m", "location accuracy with a 100 ns pulse", "target"),
         ("≈ 23 dB", "round-trip loss over 55 km (0.2 dB/km + splices)", "lossdown")]
for i, (v, l, ic) in enumerate(tiles):
    x = M + (i % 2) * 3.8; y = 3.75 + (i // 2) * 1.45
    stat(s, x, y, 3.55, v, l, vsize=30, ico=ic, side=True)
xy = XyChartData()
s1 = xy.add_series("Highest frequency the fiber can hear")
for km in [8.6] + list(range(10, 71, 2)):
    s1.add_data_point(km, C / (4 * NG * km * 1e3) / 1e3)
s2 = xy.add_series("Top of leak-noise band (5 kHz)")
s2.add_data_point(5, 5); s2.add_data_point(70, 5)
s3 = xy.add_series("Design points")
s3.add_data_point(10.2, 5.0); s3.add_data_point(55, NUM["f55"])
gf = s.shapes.add_chart(XL_CHART_TYPE.XY_SCATTER_LINES_NO_MARKERS, Inches(8.35), Inches(1.55), Inches(4.4), Inches(3.55), xy)
ch = gf.chart; ch.has_legend = False
ch.font.name = BODY; ch.font.size = Pt(11); ch.font.color.rgb = rgb(INK)
ch.has_title = True; ch.chart_title.text_frame.text = "Audible frequency vs section length"
_style_run(ch.chart_title.text_frame.paragraphs[0].runs[0], dict(font=BODY_SB, size=13, color=INK))
ser = ch.plots[0].series
ser[0].format.line.color.rgb = rgb(TURQ); ser[0].format.line.width = Pt(2.75); ser[0].smooth = True
ser[1].format.line.color.rgb = rgb(YELLOW); ser[1].format.line.width = Pt(2); ser[1].format.line.dash_style = 4
ser[2].format.line.fill.background()
ser[2].marker.style = XL_MARKER_STYLE.CIRCLE; ser[2].marker.size = 9
ser[2].marker.format.fill.solid(); ser[2].marker.format.fill.fore_color.rgb = rgb(ERR)
ser[2].marker.format.line.fill.background()
for idx, lab in enumerate(["10 km", f"55 km: {NUM['f55']:.2f} kHz"]):
    dl = ser[2].points[idx].data_label
    dl.has_text_frame = True; dl.text_frame.text = lab
    dl.position = XL_LABEL_POSITION.ABOVE if idx == 1 else XL_LABEL_POSITION.RIGHT
    _style_run(dl.text_frame.paragraphs[0].runs[0], dict(font=BODY_SB, size=11, color=INK))
xa, ya = ch.category_axis, ch.value_axis
xa.minimum_scale, xa.maximum_scale, xa.major_unit = 0, 70, 10
ya.minimum_scale, ya.maximum_scale, ya.major_unit = 0, 6, 1
ya.has_major_gridlines = True; ya.major_gridlines.format.line.color.rgb = rgb("E3E6E6")
for ax, t_ in ((xa, "fiber per channel (km)"), (ya, "kHz")):
    ax.has_title = True; ax.axis_title.text_frame.text = t_
    _style_run(ax.axis_title.text_frame.paragraphs[0].runs[0], dict(font=BODY, size=11, color=MUTED))
    ax.format.line.color.rgb = rgb(GRAY)
box(s, 8.35, 5.3, 4.4, 1.3, SOFT, shape=MSO_SHAPE.ROUNDED_RECTANGLE).adjustments[0] = 0.08
text(s, 8.55, 5.4, 4.05, 1.25, [[("Trade-off: ", dict(font=BODY_SB, color=TURQ)),
                                 ("the laser must wait for each echo, so 55 km hears only up to ~0.9 kHz while leak noise reaches 5 kHz. "
                                  "That is why DAS is paired with temperature sensing.", {})]], "body", size=13)
notes(s, "0:50. Here is my design for the whole line. Each pump station already has power, shelter and telecom, so we put one interrogator there, "
         "reading about 55 km in each direction: around 11 units for 1,200 km. With a 100 ns pulse we locate to 10 metres, "
         "and the round-trip loss is about 23 dB. But there is a trade-off: the laser cannot fire again until the echo from the far end returns, "
         "538 microseconds for 55 km, so the fastest sound we can sample is about 0.9 kHz. Leak noise goes up to 5 kHz; to hear all of it, "
         "sections would have to be about 10 km. So real systems add temperature sensing and the slow pressure wave.")

# ================================================================ 9 · FIELD
s = new(); frame(s, 9, "In the field", "From an echo to a crew on site")
pic(s, A / "cross_section_crop.png", M, 1.75, w=6.3, name="trench cross-section")
for i, (ph_, cap_, fy_) in enumerate([("WhatsApp-Image-2024-12-25-at-10.40.03-AM-1-768x1024.jpeg", "Fiber ducts laid in a sand trench", 0.55),
                                      ("pipeline-scada-control-room-operator-night-shift.webp", "The alarm lands in the control room", 0.5)]):
    pic(s, crop_to(PH / ph_, 3.0, 1.62, fy=fy_), M + i * 3.15, 4.5, w=3.0, h=1.62, skew=True, name=cap_)
    text(s, M + i * 3.15 + 0.12, 6.2, 2.9, 0.3, cap_, "cap", color=INK)
flow = [("Detect", "DAS hears a new, steady sound source at one metre"),
        ("Classify", "fixed + continuous = leak · rhythmic = digger · moving = vehicle"),
        ("Confirm", "DTS sees soil temperature change; SCADA sees a pressure drop"),
        ("Alarm", "position in km sent to SCADA (Modbus TCP/IP)"),
        ("Respond", "isolate the section, dispatch the crew to the exact point")]
for i, (t_, d_) in enumerate(flow):
    y = 1.65 + i * 0.98
    badge(s, ["waves", "funnel", "thermo", "bell", "truck"][i], 7.2, y, 0.55, fill=(ERR if t_ == "Alarm" else TURQ))
    text(s, 7.95, y - 0.04, 4.8, 0.35, f"{i + 1} · {t_}", "h3")
    text(s, 7.95, y + 0.3, 4.8, 0.6, d_, "body", size=13)
notes(s, "0:40. In the field, the cable sits in a duct at 2 o’clock, 15 to 30 cm from the pipe, the same layout as the Saudi water line. "
         "The software first detects a new steady sound, then classifies it: a leak stays in one place and never stops; "
         "a digger is rhythmic; a vehicle moves. It confirms with temperature and with the SCADA pressure, sends the alarm with the kilometre position, "
         "and the operator isolates the section and sends the crew to the exact spot.")

# ================================================================ 10 · CLOSE
s = new(); frame(s, 10, "Limits and takeaway", "What can go wrong, and what to remember", dark=True)
pic(s, A / "matrix_green.png", 8.45, 3.75, h=2.85, name="FAST matrix")
lim = [("Cable cut", "everything past the cut goes blind → read each section from both ends"),
       ("False alarms", "desert heat, traffic, wind → combine DAS + DTS + pressure"),
       ("Cost and data", "interrogators and processing → reuse spare fibers and pump stations")]
for i, (t_, d_) in enumerate(lim):
    y = 1.75 + i * 1.0
    badge(s, ["scissors", "warning", "price"][i], M, y, 0.55, fill=GREEN)
    text(s, M + 0.75, y - 0.04, 5.6, 0.35, t_, "bodyb", size=16, color=WHITE)
    text(s, M + 0.75, y + 0.3, 5.6, 0.6, d_, "body", size=13, color=BEIGE)
f = fast(s, 7.0, 1.7, 5.75, 1.75, GREEN, name="takeaway")
tf = f.text_frame; tf.margin_left = tf.margin_right = Inches(0.35); tf.word_wrap = True; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
p = tf.paragraphs[0]
r = p.add_run(); r.text = "The loss we studied in Chapter 3 is the signal that protects 1,200 km."
_style_run(r, dict(font=HEAD, size=22, color=WHITE, bold=True))
text(s, M, 5.0, 6.0, 0.5, "Thank you. Questions?", "title", size=28, color=WHITE)
notes(s, "0:30. The limits: if the cable is cut, everything beyond goes blind, so each section is read from both ends. "
         "False alarms from heat and traffic are handled by combining acoustic, temperature and pressure data. "
         "And cost is reduced by reusing fibers and stations that already exist. "
         "One sentence to remember: Rayleigh scattering, the loss we studied in Chapter 3, becomes the signal that protects 1,200 km of pipeline. Thank you.")

# ================================================================ BACKUPS
def backup(n, code, title):
    s = new(); frame(s, n, f"Backup {code} · for questions", title); return s

# B1 SNR
s = backup(11, "B1", "Why the receiver is the hard part")
rows = [("Echo power", "P = −65 dBm = 0.32 nW"), ("Responsivity", "R = 0.9 A/W (InGaAs, 1550 nm)"),
        ("APD gain, excess noise", f"M = 10, F = M^0.7 ≈ {F:.1f}"), ("Dark current", "I_{d} = 1 nA"),
        ("Bandwidth", "B = 10 MHz (100 ns pulse)"), ("Load resistance", "R_{L} = 50 kΩ, T = 300 K")]
text(s, M, 1.7, 5.6, 0.4, "Inputs", "h2")
for i, (a_, b_) in enumerate(rows):
    y = 2.2 + i * 0.55
    text(s, M, y, 2.4, 0.45, a_, "body", size=14, color=MUTED)
    text(s, M + 2.45, y, 3.4, 0.45, b_, "bodyb", size=14)
text(s, 6.9, 1.7, 5.8, 0.4, "Per-pulse result", "h2")
res = [("Signal current", f"M·R·P = {Mg*Ip*1e9:.2f} nA"),
       ("Shot + dark noise", f"2q(I_{{p}}+I_{{d}})M²FB = {shot:.2e} A²"),
       ("Thermal noise", f"4kTB/R_{{L}} = {therm:.2e} A²"),
       ("SNR", f"≈ {SNR:.1f}  ({10*math.log10(SNR):.1f} dB)")]
for i, (a_, b_) in enumerate(res):
    y = 2.2 + i * 0.55
    text(s, 6.9, y, 2.1, 0.45, a_, "body", size=14, color=MUTED)
    text(s, 9.0, y, 3.75, 0.45, b_, "bodyb", size=14, color=(ERR if a_ == "SNR" else INK))
box(s, 6.9, 4.55, 5.85, 2.05, SOFT, shape=MSO_SHAPE.ROUNDED_RECTANGLE).adjustments[0] = 0.06
text(s, 7.15, 4.7, 5.4, 1.85, ["Thermal noise dominates, so a single pulse is barely above the noise.",
                               "DTS averages thousands of pulses (temperature changes slowly): 10,000 pulses → +40 dB.",
                               "DAS cannot average away fast sound, so it uses APD gain, a high-impedance receiver and coherent phase detection."],
     "body", size=13, after=6)
notes(s, "Backup, Chapter 8 noise formulas. Values are representative, not from a datasheet.")

# B2 Raman
s = backup(12, "B2", "How the fiber measures temperature (Raman DTS)")
box(s, M, 1.75, 12.13, 1.2, SOFT, shape=MSO_SHAPE.ROUNDED_RECTANGLE).adjustments[0] = 0.1
text(s, M + 0.3, 1.9, 11.6, 0.9, [[("R(T) = I_{aS} / I_{S} = (λ_{S} / λ_{aS})⁴ · exp(−hΔν / kT)", dict(font=HEAD, bold=True, size=24, color=TURQ))],
                                  [("aS = anti-Stokes, S = Stokes · Δν ≈ 13.2 THz for silica, so hΔν/k ≈ 633 K", dict(size=15))]], "body")
for i, (v, l) in enumerate([("0.7 %/K", "change of R per kelvin at 300 K (633 / T²)"),
                            ("+6.7 %", "change of R when soil goes from 35 °C to 45 °C"),
                            ("~1 m", "typical DTS resolution; averaging makes it slow but precise")]):
    stat(s, M + i * 4.12, 3.35, 3.8, v, l, vsize=32)
text(s, M, 5.1, 12.1, 1.4, ["Why multimode fiber is common for DTS: its larger NA (Ch 2) captures more of the weak Raman light.",
                            "Why it complements DAS: a leaking liquid changes soil temperature slowly but surely, even when its sound is outside DAS’s band."],
     "body", size=14, after=6)
notes(s, "Backup. Ratio method cancels most fiber loss because both bands travel the same path.")

# B3 DFOS vs FBG
s = backup(13, "B3", "Distributed sensing vs fiber Bragg gratings")
hdr = ["", "Distributed (DAS / DTS)", "Fiber Bragg gratings"]
rws = [("Sensing points", "every metre along the whole fiber", "only where a grating is written"),
       ("Coverage", "tens of km per channel", "tens of points per fiber (wavelength multiplexing)"),
       ("Fiber", "standard telecom fiber already in the ground", "special fiber with gratings"),
       ("Best at", "long lines: where is the leak?", "known spots: valves, pumps, bends"),
       ("Pipeline role", "main leak and intrusion detection", "precise local strain and temperature")]
tbl = s.shapes.add_table(len(rws) + 1, 3, Inches(M), Inches(1.75), Inches(12.13), Inches(4.4)).table
tbl.columns[0].width = Inches(2.6); tbl.columns[1].width = Inches(4.77); tbl.columns[2].width = Inches(4.76)
for r_i, row in enumerate([hdr] + [list(x) for x in rws]):
    for c_i, val in enumerate(row):
        cell = tbl.cell(r_i, c_i); cell.text = ""
        cell.fill.solid(); cell.fill.fore_color.rgb = rgb(TURQ if r_i == 0 else (SOFT if r_i % 2 == 0 else WHITE))
        cell.margin_left = cell.margin_right = Inches(0.15)
        p_ = cell.text_frame.paragraphs[0]; r_ = p_.add_run(); r_.text = val
        _style_run(r_, dict(font=(BODY_SB if r_i == 0 or c_i == 0 else BODY), size=14,
                            color=(WHITE if r_i == 0 else (TURQ if c_i == 0 else INK))))
notes(s, "Backup. FBGs are another student’s topic; here they are the point-sensor alternative.")

# B4 NPW
s = backup(14, "B4", "Locating a leak from the pressure wave")
box(s, M + 0.5, 2.3, 11.1, 0.22, GRAY)
for x_, lab in ((M + 0.2, "Station A"), (M + 11.3, "Station B")):
    box(s, x_, 2.0, 0.9, 0.8, TURQ, shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    text(s, x_ - 0.3, 2.9, 1.5, 0.3, lab, "bodyb", size=13, color=TURQ, align=PP_ALIGN.CENTER)
lxp = M + 0.65 + 11.0 * 45 / 110
octa(s, lxp - 0.25, 2.16, 0.5, "!", fill=ERR)
arrow(s, lxp - 0.35, 2.05, M + 1.2, 2.05, color=ERR, dash=True)
arrow(s, lxp + 0.35, 2.05, M + 11.2, 2.05, color=ERR, dash=True)
text(s, M + 1.5, 1.6, 3.5, 0.3, "reaches A after t_{A} = x / a", "small", color=ERR)
text(s, lxp + 0.6, 1.6, 4.5, 0.3, "reaches B after t_{B} = (L − x) / a", "small", color=ERR)
box(s, M, 3.6, 5.9, 2.3, SOFT, shape=MSO_SHAPE.ROUNDED_RECTANGLE).adjustments[0] = 0.06
text(s, M + 0.3, 3.75, 5.4, 2.7, [[("x = (L + a·Δt) / 2", dict(font=HEAD, bold=True, size=28, color=TURQ))],
                                  [("Δt = t_{A} − t_{B},  a = pressure-wave speed in crude (~1 km/s)", dict(size=14))],
                                  [("Example: L = 110 km, Δt = −20 s → x = 45 km from A", dict(font=BODY_SB, size=15))]],
     "body", after=10)
text(s, 6.9, 3.6, 5.85, 2.9, ["When a leak opens, pressure drops suddenly and that drop travels both ways along the oil.",
                              "Same time-of-flight idea as the optical echo, but with sound in oil instead of light in glass.",
                              "DAS can sense this slow wave as very-low-frequency strain, even on a long 55 km section."],
     "body", size=14, after=8)
notes(s, "Backup. Wave speed depends on the crude and the pipe wall; ~1,000 m/s is a typical order of magnitude.")

# B5 budget
s = backup(15, "B5", "Power budget, stage by stage")
cd = CategoryChartData()
cd.categories = ["Pulse into fiber", "Backscatter (−62 dB)", "Round trip 2×55 km (−22 dB)", "Splices (−1.3 dB)"]
cd.add_series("Power (dBm)", (20, -42, -64, -65.3))
ch = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, Inches(M), Inches(1.65), Inches(7.4), Inches(4.95), cd).chart
ch.has_legend = False; ch.font.name = BODY; ch.font.size = Pt(12); ch.font.color.rgb = rgb(INK)
ch.has_title = True; ch.chart_title.text_frame.text = "Signal level at each stage (dBm)"
_style_run(ch.chart_title.text_frame.paragraphs[0].runs[0], dict(font=BODY_SB, size=13, color=INK))
pl = ch.plots[0]; pl.gap_width = 70; pl.has_data_labels = True
pl.data_labels.number_format = '0.0" dBm"'; pl.data_labels.number_format_is_linked = False
pl.data_labels.position = XL_LABEL_POSITION.OUTSIDE_END
pl.series[0].format.fill.solid(); pl.series[0].format.fill.fore_color.rgb = rgb(TURQ)
pl.series[0].invert_if_negative = False
ya = ch.value_axis; ya.minimum_scale, ya.maximum_scale, ya.major_unit = -80, 30, 20
ya.has_major_gridlines = True; ya.major_gridlines.format.line.color.rgb = rgb("E3E6E6"); ya.format.line.fill.background()
ch.category_axis.tick_label_position = XL_TICK_LABEL_POSITION.LOW
text(s, 8.4, 1.75, 4.35, 0.4, "How to read it", "h2")
text(s, 8.4, 2.3, 4.35, 4.2, ["Launch 20 dBm (100 mW peak) after the EDFA.",
                              "Rayleigh backscatter for a 100 ns pulse is about 62 dB below the pulse (typical −82 dB for 1 ns, +20 dB for 100 ns).",
                              "Fiber loss counts twice: 0.2 dB/km out and back over 55 km.",
                              "≈ −65 dBm ≈ 0.3 nW reaches the receiver: the input to slide B1."],
     "body", size=14, after=8)
notes(s, "Backup, Chapter 3 dB arithmetic and power budgeting. Circulator loss ignored for clarity.")

# B6 standards
s = backup(16, "B6", "Standards and operations")
cols = [("Standards", ["API 1130: computational pipeline monitoring for liquids (the flow-balance method)",
                       "API RP 1175: managing a pipeline leak-detection program",
                       "Operator engineering standards (Aramco SAES series) govern what is approved on its lines"]),
        ("Operations", ["Alarm triage: an operator checks DAS, DTS and SCADA pressure together",
                        "Response: reduce pressure, close block valves, dispatch the crew to the km point",
                        "Testing: simulated leaks and digging tests (12 sites on the Taif–Turubah line)",
                        "KPIs: smallest leak found, location error, time to alarm, false alarms per month"])]
for i, (h_, pts) in enumerate(cols):
    x = M + i * 6.2
    box(s, x, 1.75, 5.9, 3.9, SOFT, shape=MSO_SHAPE.ROUNDED_RECTANGLE).adjustments[0] = 0.05
    badge(s, ["shield", "dashboard"][i], x + 0.3, 1.93, 0.46)
    text(s, x + 0.92, 1.95, 4.7, 0.4, h_, "h2")
    text(s, x + 0.3, 2.5, 5.3, 4.0, [[("•  " + p_, {})] for p_ in pts], "body", size=14, after=10)
notes(s, "Backup. Verify exact standard titles and Aramco SAES numbers before quoting them.")

# ================================================================ REFERENCES
s = new(); frame(s, 17, "References", "Sources")
refs = ["East–West Crude Oil Pipeline. Wikipedia; Global Energy Monitor (GEM) wiki.",
        "US Bureau of Mines, Minerals Yearbook 1981: Saudi Arabia (48-in line, 11 pumping stations).",
        "Al Jazeera, “Saudi Arabia says East–West pipeline pumping 5.8 million bpd”, Oct 2026; Oxford Business Group (capacity).",
        "Dawn / Reuters, May 2019 (drone attack, Dawadmi and Afif stations); Al Jazeera, Nov 2026.",
        "AP Sensing, “Aramco approves new fibre optic pipeline leak detection technology”, Sep 2020.",
        "AP Sensing, case study: TPI and leak detection, water transmission pipeline, Saudi Arabia, Oct 2023.",
        "Stajanca P. et al., “Detection of leak-induced pipeline vibrations using fiber-optic DAS”, Sensors 18(9):2841, 2018.",
        "J. M. Senior, Optical Fiber Communications: Principles and Practice, 3rd ed. (EE 420 textbook).",
        "EE 420 lecture notes, Term 261: Ch 2–3 (ray and wave optics, attenuation, scattering), Ch 4–5, Ch 6–8, Ch 10.",
        "Photographs from web sources, used for education; DAS interrogator photo: Alcatel Submarine Networks (OptoDAS)."]
text(s, M, 1.7, 12.1, 5.0, [[(f"{i+1}.  ", dict(font=BODY_SB, color=TURQ)), (r_, {})] for i, r_ in enumerate(refs)],
     "body", size=14, after=7)

prs.save(OUT)

# ---------------------------------------------------------------- theme fonts + colors
tmp = OUT.with_suffix(".tmp")
with zipfile.ZipFile(OUT) as zin, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
    for item in zin.infolist():
        data = zin.read(item.filename)
        if item.filename == "ppt/theme/theme1.xml":
            x = data.decode("utf-8")
            x = re.sub(r'(<a:majorFont>\s*<a:latin typeface=")[^"]*', r'\1KFUPM', x)
            x = re.sub(r'(<a:minorFont>\s*<a:latin typeface=")[^"]*', r'\1IBM Plex Sans Arabic', x)
            for slot, val in dict(dk2=TURQ, lt2=BEIGE, accent1=TURQ, accent2=GREEN, accent3=YELLOW,
                                  accent4=BLUE, accent5=SAND, accent6=ERR).items():
                x = re.sub(rf'(<a:{slot}>)\s*<a:(srgbClr|sysClr)[^>]*/>', rf'\1<a:srgbClr val="{val}"/>', x)
            x = re.sub(r'<a:clrScheme name="[^"]*"', '<a:clrScheme name="KFUPM"', x)
            data = x.encode("utf-8")
        zout.writestr(item, data)
shutil.move(tmp, OUT)
print("saved", OUT)
