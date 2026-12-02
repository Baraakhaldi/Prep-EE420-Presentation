"""deck_kit: KFUPM-branded slide helpers for python-pptx (from the EE 420 worked example).

Usage in your slides.py:
    import deck_kit as K
    K.configure(root=..., out=..., footer="EE 420 · <Topic> · <Name>", assets=..., photos=...)
    from deck_kit import *
    s = new(); frame(s, 2, "The case", "Title")  ...
    save()            # writes the pptx and patches theme fonts/colours
Then run export.ps1 to embed fonts and export the PDF with PowerPoint.
"""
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

ROOT = pathlib.Path.cwd()
A = ROOT / "assets"                      # needs logo_primary.png, logo_negative.png, matrix_green.png, icons/
OUT = ROOT / "Deck.pptx"
PH = ROOT.parent / "Photos"
DEMO = "../Demos/demo.html"
FOOTER = "EE 420 · Topic · Name"


def configure(root=None, out=None, assets=None, photos=None, footer=None, demo=None):
    """Set paths and the footer line once, before building slides."""
    global ROOT, A, OUT, PH, FOOTER, DEMO, ICN
    if root: ROOT = pathlib.Path(root)
    A = pathlib.Path(assets) if assets else ROOT / "assets"
    OUT = pathlib.Path(out) if out else OUT
    PH = pathlib.Path(photos) if photos else ROOT.parent / "Photos"
    if footer: FOOTER = footer
    if demo: DEMO = demo
    ICN = A / "icons"

# ---------------------------------------------------------------- brand
def rgb(h): return RGBColor.from_string(h)
TURQ, GREEN, BEIGE, SAND, YELLOW, BLUE = "115F66", "009767", "ECE0C7", "AA8C6D", "F0BA4F", "71B8D4"
GRAY, ERR, INK, MUTED, WHITE, SOFT = "ADACAD", "DE5E5E", "1E2A2B", "5F6B6D", "FFFFFF", "F6F1E6"
HEAD, HEAD_BLACK = "KFUPM", "KFUPM Black"
MATH = "Cambria Math"      # neither brand font has Greek letters; these characters get their own run in MATH
_NO_GLYPH = {              # characters each brand family lacks (checked with fontTools)
    "KFUPM": re.compile("[Ͱ-Ͽµ²³¹⁰-₟←-⇿√∞]+"),
    "IBM Plex Sans Arabic": re.compile("[Ͱ-ορ-Ͽ⁰-₟]+"),   # Plex has pi, not other Greek
}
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
                st = dict(base); st.update(o)
                for r in add_runs(p, piece, st):
                    if k % 2: r._r.get_or_add_rPr().set("baseline", "-25000")
    return tb


def add_runs(p, txt, st):
    """Add txt to paragraph p in style st; characters the brand font lacks (Greek, some symbols) go in MATH."""
    fam = "KFUPM" if st.get("font", BODY).startswith("KFUPM") else "IBM Plex Sans Arabic"
    out, pos = [], 0
    for m in list(_NO_GLYPH[fam].finditer(txt)) + [None]:
        a, b = (m.start(), m.end()) if m else (len(txt), len(txt))
        for seg, math in ((txt[pos:a], False), (txt[a:b], True)):
            if seg:
                r = p.add_run(); r.text = seg; _style_run(r, dict(st, font=MATH) if math else st); out.append(r)
        pos = b
    return out


def style_chart(chart, x_title=None, y_title=None, size=11):
    """Brand a native chart: Plex text, quiet beige gridlines, no legend unless asked, optional axis titles."""
    chart.font.name = BODY; chart.font.size = Pt(size); chart.font.color.rgb = rgb(INK)
    for ax, title in ((chart.category_axis, x_title), (chart.value_axis, y_title)):
        try:
            ax.format.line.color.rgb = rgb("ADACAD")
            ax.tick_labels.font.name = BODY; ax.tick_labels.font.size = Pt(size); ax.tick_labels.font.color.rgb = rgb(MUTED)
            if ax.has_major_gridlines:
                ax.major_gridlines.format.line.color.rgb = rgb("E3DCCB"); ax.major_gridlines.format.line.width = Pt(0.75)
            if title:
                ax.has_title = True; tf = ax.axis_title.text_frame; tf.text = ""
                add_runs(tf.paragraphs[0], title, dict(font=BODY, size=size, color=MUTED))
        except (AttributeError, ValueError):
            pass
    return chart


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


def tagw(label, size=11):
    """Tag width estimate in inches (capitals and digits are wide in Plex SemiBold)."""
    return 0.28 + sum(0.112 if (c.isupper() or c.isdigit()) else 0.05 if c == " " else 0.085 for c in label) * size / 11


def tag(slide, x, y, label, fill=BEIGE, color=TURQ, size=11, w=None):
    w = w or tagw(label, size)
    s = fast(slide, x, y, w, 0.3, fill, name=f"tag {label}")
    tf = s.text_frame
    tf.margin_left = tf.margin_right = Inches(0.04); tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE; tf.word_wrap = False          # a tag never wraps to two lines
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    add_runs(p, label, dict(font=BODY_SB, size=size, color=color))
    if x + w > SW - M + 0.01:
        print(f"warning: tag '{label}' ends at {x + w:.2f} in, past the right margin ({SW - M:.2f} in)")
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
    return pic(slide, A / "icons" / f"{name}_{color}.png", x, y, w=d, h=d, name=f"icon {name}")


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
                                   ("   " + FOOTER, {})]], "cap",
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


def hide(slide):
    """Hidden backup slide: not shown in the talk or in the PDF export."""
    slide._element.set("show", "0")


# Key-terms strip at the bottom of technical slides: glossary(slide, [("DAS", "Distributed Acoustic Sensing"), ...])
GY, GH = 6.25, 0.64


def glossary(slide, items):
    card(slide, M, GY, SW - 2 * M, GH, fill="EEF5F5")
    icon(slide, "search", M + 0.18, GY + 0.16, 0.32)
    text(slide, M + 0.58, GY + 0.19, 0.9, 0.3, "Key terms", "bodyb", size=11.5, color=TURQ)
    cols = 3 if len(items) > 4 else 2
    x0 = M + 1.6; cw = (SW - M - 0.15 - x0) / cols
    for k, (term, defn) in enumerate(items):
        x = x0 + (k % cols) * cw; y = GY + 0.07 + (k // cols) * 0.27
        text(slide, x, y, cw - 0.12, 0.27, [[(term + ": ", dict(font=BODY_SB, color=TURQ)), (defn, {})]], "body", size=10.5)


def save():
    """Save the deck and patch the theme fonts + colours to the KFUPM brand."""
    OUT.parent.mkdir(parents=True, exist_ok=True)
    prs.save(OUT)
    tmp = OUT.with_suffix(".tmp")
    with zipfile.ZipFile(OUT) as zin, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            if item.filename == "ppt/theme/theme1.xml":
                x = data.decode("utf-8")
                x = re.sub(r'(<a:majorFont>\s*<a:latin typeface=")[^"]*', r'\g<1>KFUPM', x)
                x = re.sub(r'(<a:minorFont>\s*<a:latin typeface=")[^"]*', r'\g<1>IBM Plex Sans Arabic', x)
                for slot, val in dict(dk2=TURQ, lt2=BEIGE, accent1=TURQ, accent2=GREEN, accent3=YELLOW,
                                      accent4=BLUE, accent5=SAND, accent6=ERR).items():
                    x = re.sub(rf'(<a:{slot}>)\s*<a:(srgbClr|sysClr)[^>]*/>', rf'\g<1><a:srgbClr val="{val}"/>', x)
                x = re.sub(r'<a:clrScheme name="[^"]*"', '<a:clrScheme name="KFUPM"', x)
                data = x.encode("utf-8")
            zout.writestr(item, data)
    shutil.move(tmp, OUT)
    print("saved", OUT)
