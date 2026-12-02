"""Skeleton deck: the 9-slide story from SKILL.md (+ 2 hidden backups), one example of every slide type.

Project setup (06-deck-build.md, step 1) puts these files in place:
    <project>/Deck/_build/slides.py      <- this file, renamed
    <project>/Deck/_build/deck_kit.py    <- templates/deck/deck_kit.py
    <project>/Deck/_build/export.ps1     <- templates/deck/export.ps1
    <project>/Deck/assets/               <- everything in the skill's assets/brand/ (logos, matrix, icons/)
    <project>/Photos/                    <- the student's photos
Run:  python slides.py   then   powershell -NoProfile -ExecutionPolicy Bypass -File export.ps1 -Deck ..\<DECK_NAME>.pptx
Replace every <placeholder>, delete what you don't need. Every number on a slide comes from NUM, so text, charts and
notes always agree. Run inside the skill (templates/deck) it builds skeleton_preview.pptx from the skill's assets.
"""
import math, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import deck_kit as K

DECK_NAME = "<Topic>_Deck"                                # file name of the deck, no extension
FOOTER = "EE 420 · <Topic> · <Your name>"
if (HERE.parents[1] / "SKILL.md").exists():               # running inside the skill repo: preview build
    K.configure(root=HERE, out=HERE / "skeleton_preview.pptx", assets=HERE.parents[1] / "assets" / "brand",
                photos=HERE, footer=FOOTER, demo="../Demos/demo.html")
else:                                                     # running in <project>/Deck/_build
    K.configure(root=HERE.parent, out=HERE.parent / f"{DECK_NAME}.pptx", assets=HERE.parent / "assets",
                photos=HERE.parents[1] / "Photos", footer=FOOTER, demo="../Demos/demo.html")
from deck_kit import *                                    # noqa: E402,F401

# ---------------------------------------------------------------- numbers (OUR CALCULATION, from course formulas)
C, NG = 3e8, 1.468
NUM = dict(res100=C * 100e-9 / (2 * NG), f70=C / (4 * NG * 70e3) / 1e3)

# ================================================================ 1 · TITLE (dark)
s = new()
bg = s.background.fill; bg.solid(); bg.fore_color.rgb = rgb(TURQ)
pic(s, K.A / "matrix_green.png", 6.35, 2.35, h=5.15, name="FAST matrix")
fast(s, 7.2, 0.95, 5.6, 3.3, "1A7A82", name="title photo placeholder (use pic(..., skew=True) with crop_to)")
pic(s, K.A / "logo_negative.png", M, 0.55, w=2.3, name="KFUPM logo")
text(s, M, 2.05, 6.2, 0.3, "EE 420 · OPTICAL FIBER COMMUNICATIONS · TERM PROJECT", "kicker", color=BEIGE)
text(s, M, 2.45, 6.4, 2.3, "<Your talk title>", "title", font=HEAD_BLACK, size=44, bold=False, color=WHITE, line=0.95)
text(s, M, 4.75, 6.0, 0.8, "Case study: <one line about the real case>", "body", size=18, color=BEIGE)
text(s, M, 6.15, 6, 0.32, "<Name> · <ID>", "bodyb", color=WHITE)
text(s, M, 6.5, 6, 0.3, "Instructor: <name> · Term <nnn>", "small", color=BEIGE)
notes(s, "0:15. <opening line>")

# ================================================================ 2 · CASE (stats + cards)
s = new(); frame(s, 2, "The case", "<Name of the real system>")
tag(s, 10.95, 0.47, "REAL · CITED", fill=GREEN, color=WHITE, w=1.75)
card(s, M, 1.5, 7.3, 4.6); text(s, M + 0.3, 3.6, 6.7, 0.5, "map or photo here (redrawn, never a watermarked web image)", "small", align=PP_ALIGN.CENTER)
for i, (v, l, ic) in enumerate([("~210 km", "length of the monitored line", "ruler"), ("40 in", "pipe diameter", "diameter")]):
    stat(s, 8.3, 1.55 + i * 1.3, 4.43, v, l, vsize=30, ico=ic, side=True)
card(s, 8.3, 4.15, 4.43, 1.05); badge(s, "warning", 8.45, 4.3, 0.44, fill=ERR)
text(s, 9.03, 4.27, 3.6, 0.85, [[("Threat: ", dict(font=BODY_SB, color=ERR)), ("<why the problem matters>", {})]], "body", size=12.5)
text(s, M, 6.45, 7.3, 0.3, "Source: <case study, year>.", "cap")
notes(s, "0:50. <script>")

# ================================================================ 3 · PHYSICS (formula cards + key terms)
s = new(); frame(s, 3, "The physics", "<One-line physics idea>")
card(s, M, 1.5, SW - 2 * M, 2.9, "F6F1E6")
text(s, M, 2.8, SW - 2 * M, 0.4, "diagram: pulse goes out, echo comes back (draw it with shapes or a rendered PNG)", "small", align=PP_ALIGN.CENTER)
fc = [("Where is it?", "z = c·t / 2n", "an echo at 250 µs → 25.5 km", "Ray optics", "pin"),
      ("How sharp?", "Δz = c·τ / 2n", f"a 100 ns pulse → {NUM['res100']:.1f} m", "Ch 3 · OTDR", "target"),
      ("What changes?", "Rayleigh → sound", "the loss mechanism is the signal", "Ch 3", "waves")]
for i, (q_, f_, e_, ch_, ic) in enumerate(fc):
    x = M + i * 4.12
    card(s, x, 4.62, 3.86, 1.48)
    icon(s, ic, x + 0.25, 4.72, 0.32)
    text(s, x + 0.65, 4.74, 2.0, 0.3, q_, "bodyb", size=13, color=MUTED)
    tag(s, x + 3.86 - 0.25 - tagw(ch_), 4.74, ch_)
    text(s, x + 0.25, 5.1, 3.5, 0.5, f_, "formula")
    text(s, x + 0.25, 5.66, 3.5, 0.4, e_, "body", size=14)
glossary(s, [("DAS", "Distributed Acoustic Sensing (vibration)"), ("DTS", "Distributed Temperature Sensing"),
             ("OTDR", "locating a point by the echo’s return time"), ("Rayleigh", "light scattered back by glass flaws")])
notes(s, "0:50. <script>")

# ================================================================ 4 · SYSTEM (blocks with chapter tags)
s = new(); frame(s, 4, "The system", "Every block is a chapter")
blocks = [("DFB laser", "1550 nm", "Ch 6–7", "laser"), ("EDFA", "boosts the pulse", "Ch 10", "amp"),
          ("APD", "weak echo in", "Ch 8", "photodiode"), ("DSP", "decides", "Signal proc.", "chip")]
for i, (t_, d_, c_, ic) in enumerate(blocks):
    x = M + i * 3.05
    box(s, x, 1.8, 2.6, 1.2, TURQ, shape=MSO_SHAPE.ROUNDED_RECTANGLE).adjustments[0] = 0.12
    icon(s, ic, x + 1.11, 1.9, 0.38, "white")
    text(s, x + 0.1, 2.32, 2.4, 0.35, t_, "bodyb", color=WHITE, align=PP_ALIGN.CENTER)
    text(s, x + 0.1, 2.65, 2.4, 0.3, d_, "body", size=12, color=BEIGE, align=PP_ALIGN.CENTER)
    tag(s, x + 1.3 - tagw(c_) / 2, 3.08, c_)
    if i < 3: arrow(s, x + 2.64, 2.4, x + 3.01, 2.4, color=TURQ, w=2)
card(s, M, 3.7, SW - 2 * M, 2.35)
text(s, M + 0.3, 3.85, SW - 2 * M - 0.6, 2.1, [[("Under the chain: ", dict(font=BODY_SB, color=TURQ)),
     ("one line per block on why this part was chosen (link budget, noise, wavelength) and the lecture it comes from.", {})]], "body", size=14)
notes(s, "0:45. <script>")

# ================================================================ 5 · DEPLOYMENT + COURSE CHECK (native chart, our calculation)
s = new(); frame(s, 5, "How it was deployed", "<What the formula tells us about the design>")
tag(s, M, 1.5, "COURSE CHECK · OUR CALCULATION", fill=YELLOW, color=INK, w=3.4)
xy = XyChartData(); s1 = xy.add_series("f max")
for km in range(10, 81, 2):
    s1.add_data_point(km, C / (4 * NG * km * 1e3) / 1e3)
ch = s.shapes.add_chart(XL_CHART_TYPE.XY_SCATTER_LINES_NO_MARKERS, Inches(M), Inches(1.95), Inches(7.3), Inches(4.1), xy).chart
ch.has_legend = False
style_chart(ch, x_title="Section length (km)", y_title="Highest sound frequency (kHz)")
ch.plots[0].series[0].format.line.color.rgb = rgb(TURQ); ch.plots[0].series[0].format.line.width = Pt(2.75)
ch.plots[0].series[0].smooth = False
card(s, 8.35, 1.95, 4.4, 2.0)
text(s, 8.55, 2.05, 4.05, 1.8, [[("Why it fits: ", dict(font=BODY_SB, color=TURQ)),
     (f"a 70 km section can only sample sound up to ~{NUM['f70']:.2f} kHz …", {})]], "body", size=13)
notes(s, "0:50. <script>")

# ================================================================ 6 · REAL RESULTS (figures from the source, cited)
s = new(); frame(s, 6, "Results", "<What the real system detected>")
tag(s, 10.95, 0.47, "REAL · CITED", fill=GREEN, color=WHITE, w=1.75)
for i in range(2):
    x = M + i * 6.15
    card(s, x, 1.55, 5.9, 3.6, "F6F1E6")
    text(s, x + 0.2, 3.15, 5.5, 0.4, f"figure {i + 1} from the case study (crop_to + pic, never stretched)", "small", align=PP_ALIGN.CENTER)
    text(s, x, 5.25, 5.9, 0.55, [[(f"Figure {i + 1}: ", dict(font=BODY_SB, color=TURQ)), ("<what it shows, in one line>", {})]], "body", size=13)
text(s, M, 6.45, 12, 0.3, "Source: <case study, year>, figures <n> and <m>.", "cap")
notes(s, "0:40. <script>")

# ================================================================ 7 · EVIDENCE READ FIELD BY FIELD (numbered callouts)
s = new(); frame(s, 7, "The real evidence", "<One real screen/record, read field by field>")
tag(s, 10.95, 0.47, "REAL · CITED", fill=GREEN, color=WHITE, w=1.75)
card(s, M, 1.55, 7.4, 4.75, "F6F1E6")
text(s, M + 0.2, 3.7, 7.0, 0.4, "the real alarm screen / log / trace (cropped, cited)", "small", align=PP_ALIGN.CENTER)
calls = [("When", "<date and time on the record>"), ("Where", "<position field and what it means>"),
         ("What", "<event class and how the software decided>"), ("Why it matters", "<link back to the physics slide>")]
for i, (k_, d_) in enumerate(calls):
    octa(s, M + 0.35 + i * 1.6, 2.0 + (i % 2) * 2.2, 0.5, str(i + 1), fill=ERR)   # on the image: move onto its field
    octa(s, 8.35, 1.6 + i * 1.18, 0.46, str(i + 1), fill=ERR)
    text(s, 8.98, 1.58 + i * 1.18, 3.75, 0.32, k_, "h3", size=15)
    text(s, 8.98, 1.9 + i * 1.18, 3.75, 0.7, d_, "body", size=13)
text(s, M, 6.45, 7.4, 0.3, "Source: <case study, year>, figure <n>.", "cap")
notes(s, "0:35. <script>")

# ================================================================ 8 · DEMO (beige, button to the offline demo)
s = new(); frame(s, 8, "Live demo", "<From event to alarm>")
bg = s.background.fill; bg.solid(); bg.fore_color.rgb = rgb(BEIGE)
fast(s, M, 1.6, 7.35, 4.13, "D8CCB0", name="demo still placeholder (pic(demo_still, skew=True))")
for i, (k_, t_, d_) in enumerate([("E", "Event 1", "what appears, what is decided"), ("L", "Event 2", "what appears, what is decided")]):
    octa(s, 8.35, 1.7 + i * 1.12, 0.58, k_, fill=(ERR if k_ == "L" else TURQ))
    text(s, 9.1, 1.67 + i * 1.12, 3.6, 0.35, f"Press {k_} · {t_}", "h3")
    text(s, 9.1, 2.02 + i * 1.12, 3.6, 0.75, d_, "body", size=13.5)
btn = fast(s, 8.35, 5.2, 4.35, 0.75, GREEN, name="Open live demo button")
btn.click_action.hyperlink.address = K.DEMO
p = btn.text_frame.paragraphs[0]; p.alignment = PP_ALIGN.CENTER; btn.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
add_runs(p, "▶  Open the live demo", dict(font=BODY_SB, size=18, color=WHITE))
text(s, M, 5.85, 7.3, 0.6, "A simulation built for this talk, following the real layout. Not real data.", "small", color=INK)
notes(s, "1:15. <demo script>")

# ================================================================ 9 · CLOSE (dark)
s = new(); frame(s, 9, "Limits and takeaway", "What can go wrong, and what to remember", dark=True)
pic(s, K.A / "matrix_green.png", 8.45, 3.75, h=2.85, name="FAST matrix")
for i, (ic, t_, d_) in enumerate([("scissors", "Limit 1", "and its fix"), ("warning", "Limit 2", "and its fix")]):
    badge(s, ic, M, 1.75 + i * 1.0, 0.55, fill=GREEN)
    text(s, M + 0.75, 1.71 + i * 1.0, 5.6, 0.35, t_, "bodyb", size=16, color=WHITE)
    text(s, M + 0.75, 2.05 + i * 1.0, 5.6, 0.6, d_, "body", size=13, color=BEIGE)
f = fast(s, 7.0, 1.7, 5.75, 1.75, GREEN, name="takeaway")
f.text_frame.word_wrap = True; f.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
f.text_frame.margin_left = f.text_frame.margin_right = Inches(0.45)
f.text_frame.paragraphs[0].alignment = PP_ALIGN.LEFT                 # brand: body text is left-aligned
add_runs(f.text_frame.paragraphs[0], "<One sentence to remember>", dict(font=HEAD, size=21, color=WHITE, bold=True))
text(s, M, 5.55, 6.0, 0.5, "Thank you.", "title", size=28, color=WHITE)
notes(s, "0:40. <script>")

# ================================================================ B1, B2 · HIDDEN BACKUPS (left out of the PDF)
for b in (1, 2):
    s = new(); frame(s, 9 + b, f"Backup B{b} · for questions", "<Likely Q&A topic, e.g. receiver SNR / power budget>"); hide(s)
    notes(s, "Backup: <why it might be asked, the working step by step>")

save()
