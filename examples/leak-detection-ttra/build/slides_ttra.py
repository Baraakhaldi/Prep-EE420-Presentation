# ---------------------------------------------------------------- numbers (TTRA channels: 50 km and 70 km)
# Spliced into build_deck.py by assemble.py. Slides 3-4 (physics, interrogator) are inserted at the marker below.
C, NG = 3e8, 1.468
q, kB, T = 1.602e-19, 1.381e-23, 300
L70, L50 = 70e3, 50e3
loss70 = 2 * 0.2 * 70 + 2 * (70 / 4) * 0.05            # fiber both ways + a splice every ~4 km, both ways
P_rx_dbm = 20 - 62 - loss70                           # launch 20 dBm, backscatter -62 dB (100 ns pulse)
P_rx = 10 ** (P_rx_dbm / 10) * 1e-3
R, Mg, x_exc, Id, B, RL = 0.9, 10, 0.7, 1e-9, 10e6, 50e3
F = Mg ** x_exc
Ip = R * P_rx
sig = (Mg * Ip) ** 2
shot = 2 * q * (Ip + Id) * Mg ** 2 * F * B
therm = 4 * kB * T * B / RL
SNR = sig / (shot + therm)
P_LO = 1e-3
i_coh = 2 * R * math.sqrt(P_LO * P_rx)                # coherent detection with a 1 mW local oscillator
NUM = dict(res100=C * 100e-9 / (2 * NG), z250=C * 250e-6 / (2 * NG) / 1e3, T70=2 * NG * L70 / C * 1e6,
           rate70=C / (2 * NG * L70) / 1e3, f70=C / (4 * NG * L70) / 1e3, f50=C / (4 * NG * L50) / 1e3,
           L5k=C / (4 * NG * 5e3) / 1e3, loss70=loss70, Prx=P_rx_dbm, PrxpW=P_rx * 1e12)
print({k: round(v, 3) for k, v in NUM.items()})
print(f"Ip={Ip:.3e} shot={shot:.3e} therm={therm:.3e} SNR={SNR:.3f} ({10*math.log10(SNR):.1f} dB) i_coh={i_coh:.2e}")
FIG = PH / "TTRA case study (AP Sensing 2023)"
TITLE_PHOTO = PH / "gen_title.png" if (PH / "gen_title.png").exists() else A / "title_taif.jpg"   # Taif highlands, photo: SPA

# Key-terms strip at the bottom of slides 3-6 (one short definition per term used on the slide)
GLOSS = {
    3: [("DAS", "Distributed Acoustic Sensing (vibration)"), ("DTS", "Distributed Temperature Sensing"),
        ("OTDR", "locating a point by the echo’s return time"), ("Rayleigh", "light scattered back by tiny glass flaws"),
        ("Raman", "shifted light; anti-Stokes rises with heat"), ("Brillouin", "shifted light that tracks strain")],
    4: [("Interrogator", "sends pulses, reads the echoes"), ("DFB laser", "one very narrow wavelength (Ch 7)"),
        ("EDFA", "erbium-doped fiber amplifier (Ch 10)"), ("Circulator", "sends light out, routes the echo back"),
        ("APD", "avalanche photodiode with internal gain"), ("SCADA", "the operators’ control-room system")],
    5: [("N5200A", "the AP Sensing DAS model used on TTRA"), ("Substation", "building that houses the DAS units"),
        ("Single-mode fiber", "carries one light mode (Ch 2)"), ("Modbus TCP/IP", "protocol that carries the alarms"),
        ("T (round trip)", "pulse out + echo back = 2nL/c"), ("Nyquist", "highest sound = half the pulse rate")],
    6: [("Waterfall", "distance × time map of vibration"), ("TPI", "third-party intrusion, e.g. digging"),
        ("SmartVision", "AP Sensing’s operator software"), ("Commissioning", "the system’s official start of service")],
}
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

# ================================================================ 1 · TITLE
s = new()
bg = s.background.fill; bg.solid(); bg.fore_color.rgb = rgb(TURQ)
pic(s, A / "matrix_green.png", 6.35, 2.35, h=5.15, name="FAST matrix")
pic(s, crop_to(TITLE_PHOTO, 5.6, 3.3, fy=0.6), 7.2, 0.95, w=5.6, h=3.3, skew=True, name="title photo in FAST container")
pic(s, A / "logo_negative.png", M, 0.55, w=2.3, name="KFUPM logo")
text(s, M, 2.05, 6.2, 0.3, "EE 420 · OPTICAL FIBER COMMUNICATIONS · TERM PROJECT", "kicker", color=BEIGE)
text(s, M, 2.45, 6.4, 2.3, "A Leak Detction Using Fiber", "title",
     font=HEAD_BLACK, size=44, bold=False, color=WHITE, line=0.95)
text(s, M, 4.75, 6.0, 0.8, "Case study: fiber-optic intrusion and leak monitoring on Saudi Arabia’s TTRA water transmission system",
     "body", size=18, color=BEIGE)
text(s, M, 6.15, 6, 0.32, "Baraa · <ID>", "bodyb", color=WHITE, size=15)
text(s, M, 6.5, 6, 0.3, "Instructor: <Instructor> · Term 261", "small", color=BEIGE)
notes(s, "0:15. Good afternoon. My topic is pipeline leak detection, through a real Saudi case: the TTRA water transmission system, "
         "where one optical fiber buried beside the pipe listens to 210 km of line, using exactly what we studied in EE 420.")

# ================================================================ 2 · THE LINE AND THE THREAT
s = new(); frame(s, 2, "The case", "The TTRA water line, Taif to Al Baha")
tag(s, 10.95, 0.47, "REAL · CITED", fill=GREEN, color=WHITE, w=1.75)
pic(s, A / "ttra_map.png", M, 1.5, w=7.3, name="TTRA route map")
for i, (v, l, ic) in enumerate([("~210 km", "monitored line: Taif → Abu Raka → Al Baha", "ruler"),
                                ("40 in", "new section Taif → Abu Raka, joined to the existing line", "diameter")]):
    stat(s, 8.3, 1.55 + i * 1.3, 4.43, v, l, vsize=30, ico=ic, side=True)
card(s, 8.3, 4.15, 4.43, 1.05)
badge(s, "drop", 8.45, 4.3, 0.44)
text(s, 9.03, 4.27, 3.6, 0.85, [[("Water: ", dict(font=BODY_SB, color=TURQ)),
                                 ("desalinated at Shoaiba on the Red Sea, pumped up to Taif, then on to the villages and Al Baha", {})]],
     "body", size=12.5)
card(s, 8.3, 5.35, 4.43, 1.35)
badge(s, "warning", 8.45, 5.5, 0.44, fill=ERR)
text(s, 9.03, 5.47, 3.6, 1.2, [[("Threat: ", dict(font=BODY_SB, color=ERR)),
                                 ("the line runs through areas with heavy construction. The owner wanted diggers stopped "
                                  "before they hit the pipe or the cable, and leaks located.", {})]], "body", size=12.5)
text(s, M, 6.45, 7.3, 0.3, "Source: AP Sensing, TTRA case study (2023). Map redrawn; positions approximate.", "cap")
notes(s, "0:50. This is the TTRA water transmission system. Water is desalinated at Shoaiba on the Red Sea and pumped up to Taif in the mountains. "
         "From Taif, a new 40-inch section runs to Abu Raka and joins the existing line to Al Baha: about 210 km in total, serving villages along the way. "
         "The problem: the route passes through heavy construction. One excavator bite can break the pipe and the fiber, "
         "so the owner wanted to catch digging before damage, and to find leaks.")

# ================================================================ 3-4 · PHYSICS + INTERROGATOR (inserted by assemble.py)
#@@PHYSICS_SYSTEM@@

# ================================================================ 5 · HOW IT WAS DEPLOYED + COURSE CHECK
s = new(); frame(s, 5, "How it was deployed", "Six DAS units guard 210 km")
tag(s, M, 1.5, "REAL · FROM THE CASE STUDY", fill=GREEN, color=WHITE, w=3.0)
pic(s, A / "ttra_layout.png", M, 1.85, w=7.3, name="TTRA deployment layout")
pic(s, crop_to(PH / "gen_trench.webp", 3.75, 1.42, fy=0.6), M, 4.48, w=3.75, h=1.42, skew=True, name="trench illustration")
text(s, M, 5.93, 3.75, 0.25, "real duct: 15–30 cm above-right of pipe", "cap")
facts = [("server", "6 DAS units", "AP Sensing N5200A"), ("ruler", "50 / 70 km", "range of each unit"),
         ("pipe", "2 o’clock", "duct, 15–30 cm from the pipe"), ("bell", "SCADA", "alarms via Modbus TCP/IP")]
for i, (ic, v, l) in enumerate(facts):
    y = 4.45 + i * 0.41
    badge(s, ic, 4.6, y + 0.02, 0.36)
    text(s, 5.15, y, 2.8, 0.3, v, "bodyb", size=14, color=TURQ)
    text(s, 5.15, y + 0.22, 2.8, 0.25, l, "small", size=11, color=INK)
tag(s, 8.35, 1.5, "COURSE CHECK · OUR CALCULATION", fill=YELLOW, color=INK, w=3.4)
xy = XyChartData()
s1 = xy.add_series("Highest frequency the fiber can hear")
for km in [8.6] + list(range(10, 81, 2)):
    s1.add_data_point(km, C / (4 * NG * km * 1e3) / 1e3)
s3 = xy.add_series("TTRA channel lengths")
s3.add_data_point(50, NUM["f50"]); s3.add_data_point(70, NUM["f70"])
gf = s.shapes.add_chart(XL_CHART_TYPE.XY_SCATTER_LINES_NO_MARKERS, Inches(8.35), Inches(1.85), Inches(4.4), Inches(2.75), xy)
ch = gf.chart; ch.has_legend = False
ch.font.name = BODY; ch.font.size = Pt(11); ch.font.color.rgb = rgb(INK)
ch.has_title = True; ch.chart_title.text_frame.text = "Highest audible frequency vs channel length"
_style_run(ch.chart_title.text_frame.paragraphs[0].runs[0], dict(font=BODY_SB, size=12, color=INK))
ser = ch.plots[0].series
ser[0].format.line.color.rgb = rgb(TURQ); ser[0].format.line.width = Pt(2.75); ser[0].smooth = True
ser[1].format.line.fill.background()
ser[1].marker.style = XL_MARKER_STYLE.CIRCLE; ser[1].marker.size = 9
ser[1].marker.format.fill.solid(); ser[1].marker.format.fill.fore_color.rgb = rgb(ERR)
ser[1].marker.format.line.fill.background()
for idx, lab in enumerate([f"50 km: {NUM['f50']:.2f} kHz", f"70 km: {NUM['f70']:.2f} kHz"]):
    dl = ser[1].points[idx].data_label
    dl.has_text_frame = True; dl.text_frame.text = lab; dl.position = XL_LABEL_POSITION.ABOVE
    _style_run(dl.text_frame.paragraphs[0].runs[0], dict(font=BODY_SB, size=11, color=INK))
xa, ya = ch.category_axis, ch.value_axis
xa.minimum_scale, xa.maximum_scale, xa.major_unit = 0, 80, 10
ya.minimum_scale, ya.maximum_scale, ya.major_unit = 0, 6, 1
ya.has_major_gridlines = True; ya.major_gridlines.format.line.color.rgb = rgb("E3E6E6")
for ax, t_ in ((xa, "fiber per DAS unit (km)"), (ya, "kHz")):
    ax.has_title = True; ax.axis_title.text_frame.text = t_
    _style_run(ax.axis_title.text_frame.paragraphs[0].runs[0], dict(font=BODY, size=11, color=MUTED))
    ax.format.line.color.rgb = rgb(GRAY)
card(s, 8.35, 4.72, 4.4, 1.38)
text(s, 8.55, 4.8, 4.05, 1.25, [[("Why it fits: ", dict(font=BODY_SB, color=TURQ)),
                                 (f"a 70 km unit must wait {NUM['T70']:.0f} µs for each echo, so it hears up to ~{NUM['f70']:.1f} kHz. "
                                  "Digging makes large, low-frequency shaking: a perfect match. Leak noise is higher, "
                                  "so TTRA confirms leaks with temperature too.", {})]], "body", size=12.5)
glossary(s, GLOSS[5])
notes(s, "0:55. Here is how it was really built. Six single-channel DAS units, each with a 50 or 70 km range, sit in four substations along the line. "
         "Each uses one fiber of a 72-fiber cable in a duct at 2 o’clock, 15 to 30 cm from the pipe. Alarms go to the owner’s SCADA, "
         "and an operator can click an alarm and listen to the fiber. Now the course check: on a 70 km unit, the laser must wait about 685 microseconds "
         "for the echo from the far end, so it can only sample sound up to about 0.7 kHz. Digging is big, low-frequency shaking, so it fits perfectly. "
         "Leak noise is higher, which is exactly why the case study says leaks are classified with high-frequency signals plus a temperature change.")

# ================================================================ 6 · WHAT IT SAW
s = new(); frame(s, 6, "Results", "What the fiber saw on the TTRA line")
tag(s, 10.95, 0.47, "REAL · CITED", fill=GREEN, color=WHITE, w=1.75)
pic(s, FIG / "fig1_digging_tests.png", M, 1.55, w=7.5, name="TTRA digging tests and waterfalls")
text(s, M, 4.7, 7.5, 0.4, "Digging tests on the TTRA line: each site before digging (left) and its DAS waterfall while digging (right). "
     "Figure: AP Sensing case study, 2023.", "cap")
for i, (ic, t_) in enumerate([("target", "Each bright stripe is one bucket strike at one spot, located by z = c·t / 2n"),
                              ("waves", "Soil type and distance to the cable change the stripe’s width and strength")]):
    icon(s, ic, M, 5.2 + i * 0.45, 0.34)
    text(s, M + 0.5, 5.2 + i * 0.45, 7.3, 0.4, t_, "body", size=13.5)
card(s, 8.85, 1.55, 3.88, 2.55)
card_head(s, 9.05, 1.72, 3.5, "approved", "Detected and verified")
for i, t_ in enumerate(["Trenching", "Jackhammering", "Asphalt breaking", "Road construction"]):
    text(s, 9.15, 2.35 + i * 0.4, 3.4, 0.35, "✓  " + t_, "body", size=14)
text(s, 9.05, 3.95 - 0.02, 3.6, 0.3, "real activities since commissioning", "cap", color=MUTED)
pic(s, FIG / "fig2_alarm_abu_raka_al_baha.png", 9.14, 4.25, w=3.3, name="real TPI alarm screen")
text(s, 8.85, 6.0, 3.88, 0.22, "Real TPI alarm: read field by field on the next slide", "cap", align=PP_ALIGN.CENTER)
glossary(s, GLOSS[6])
notes(s, "0:40. These are real results from the line. To tune the alarms, they dug with excavators at twelve sites with different soils. "
         "Each pair shows the site and its waterfall: distance across, time down. Every bright stripe is one bucket strike at one location. "
         "Since commissioning, real trenching, jackhammering, asphalt breaking and road construction were detected and verified, "
         "and each one became an alarm for the operators. Let me open one of those real alarms.")

# ================================================================ 7 · THE REAL ALARM
s = new(); frame(s, 7, "The real alarm", "One real TPI alarm, read field by field")
tag(s, 10.95, 0.47, "REAL · CITED", fill=GREEN, color=WHITE, w=1.75)
from PIL import Image as _Img
CROP = (170, 100, 1484, 690)                                     # pixels of fig2_alarm_abu_raka_al_baha.png (1484 x 776)
_src = _Img.open(FIG / "fig2_alarm_abu_raka_al_baha.png").convert("RGB").crop(CROP)
_src = _src.resize((_src.width * 2, _src.height * 2), _Img.LANCZOS)
_src.save(A / "alarm_crop.png")
IX, IY, IW = M + 0.3, 1.55, 8.3
SC = IW / (CROP[2] - CROP[0]); IH = (CROP[3] - CROP[1]) * SC
box(s, IX - 0.04, IY - 0.04, IW + 0.08, IH + 0.08, None, line="C9D3D4", lw=1)
pic(s, A / "alarm_crop.png", IX, IY, w=IW, h=IH, name="real TPI alarm screen (AP Sensing SmartVision)")
sx = lambda px: IX + (px - CROP[0]) * SC
sy = lambda py: IY + (py - CROP[1]) * SC
ALARM_ITEMS = [   # (title, explanation, image box in pixels, colour, where the number badge sits)
    ("Pipeline bar", "the existing line, Abu Raka → Al Baha; its colour is the live vibration", (200, 296, 1305, 322), TURQ, "l"),
    ("Stations", "triangles mark stations along the line (here: Mandaq)", (976, 316, 1016, 380), TURQ, "b"),
    ("Colour scale", "blue = quiet · green = normal · red = strong vibration", (1322, 130, 1442, 680), TURQ, "t"),
    ("The activity", "red cluster near Al Baha: the digging the fiber felt", (1130, 288, 1296, 330), ERR, "t"),
    ("What", "a DAS alarm of type TPI (third-party intrusion), alarm #9763686", (244, 428, 392, 482), GREEN, "l"),
    ("When", "started 10 May 2023 at 10:45:03 and lasted 1 min 35 s", (692, 428, 928, 494), GREEN, "r"),
    ("Where", "206,947 m along the line = 30,857 m along the fiber of unit Ch 1 (echo time)", (244, 496, 568, 536), GREEN, "l"),
    ("Zone", "between manholes MH271 and MH272: where the crew is sent", (244, 548, 472, 572), GREEN, "r"),
]
BD = 0.34
for k, (t_, d_, (x0, y0, x1, y1), col, where) in enumerate(ALARM_ITEMS):
    bx, by, bw_, bh_ = sx(x0) - 0.03, sy(y0) - 0.03, (x1 - x0) * SC + 0.06, (y1 - y0) * SC + 0.06
    box(s, bx, by, bw_, bh_, None, line=col, lw=2.25, shape=MSO_SHAPE.ROUNDED_RECTANGLE).adjustments[0] = 0.08
    if where == "l": ox, oy = bx - BD - 0.04, by + bh_ / 2 - BD / 2
    elif where == "r": ox, oy = bx + bw_ + 0.04, by + bh_ / 2 - BD / 2
    elif where == "t": ox, oy = bx + bw_ / 2 - BD / 2, by - BD - 0.04
    else: ox, oy = bx + bw_ / 2 - BD / 2, by + bh_ + 0.04
    octa(s, ox, oy, BD, str(k + 1), fill=col, size=12)
    ly = 1.42 + k * 0.665                                           # explanation list on the right
    octa(s, 9.35, ly + 0.02, 0.32, str(k + 1), fill=col, size=11)
    text(s, 9.8, ly - 0.02, 2.95, 0.3, t_, "bodyb", size=13, color=(ERR if col == ERR else TURQ))
    text(s, 9.8, ly + 0.23, 2.95, 0.38, d_, "body", size=10.5)
card(s, IX - 0.04, IY + IH + 0.22, IW + 0.08, 0.72)
badge(s, "bell", IX + 0.12, IY + IH + 0.34, 0.46, fill=ERR)
text(s, IX + 0.75, IY + IH + 0.3, IW - 0.9, 0.6, [[("Every alarm carries type · time · location. ", dict(font=BODY_SB, color=TURQ)),
     ("It goes to the owner’s SCADA over Modbus TCP/IP, and the operator can click it to listen to the fiber at that spot.", {})]],
     "body", size=13)
text(s, IX, 6.6, IW, 0.25, "Real screen: AP Sensing SmartVision, existing line Abu Raka → Al Baha (TTRA case study 2023, Figure 2).", "cap")
notes(s, "0:35. This is one real alarm from the line. On the map: the bar is the existing line from Abu Raka to Al Baha, the triangles are stations, "
         "and the colour scale shows vibration energy. Near Al Baha the fiber felt strong vibration: that red cluster is the activity. "
         "The pop-up is the alarm. What: a DAS alarm of type TPI, third-party intrusion. When: it started at 10:45 on 10 May 2023 and lasted about a minute and a half. "
         "Where: 206,947 metres along the line, which is 30,857 metres along the fiber of that DAS unit, found from the echo time, z equals c t over 2n. "
         "And the zone, between manholes 271 and 272, tells the crew exactly where to go. Type, time and location: every alarm carries all three.")

# ================================================================ 8 · LIVE DEMO
s = new(); frame(s, 8, "Live demo", "From a bucket strike to an alarm")
bg = s.background.fill; bg.solid(); bg.fore_color.rgb = rgb(BEIGE)
still = A / "demo_still.png"
pic(s, crop_to(still, 7.35, 4.13), M, 1.6, w=7.35, h=4.13, skew=True, name="demo still")
text(s, M, 5.85, 7.3, 0.6, "A simulation built for this talk, following the TTRA layout (40-inch pipe, cable at 2 o’clock). "
     "Not real data.", "small", color=INK)
steps = [("E", "Digging", "bright dots at one spot, one per bucket strike → digging alarm, team sent"),
         ("L", "Leak", "a steady bright line, then the soil cools → LEAK alarm with its km"),
         ("i", "Read the card", "the box on the 3D view explains each step as it happens")]
for i, (k_, t_, d_) in enumerate(steps):
    y = 1.7 + i * 1.12
    if k_ == "i": badge(s, "dashboard", 8.35, y, 0.58)
    else: octa(s, 8.35, y, 0.58, k_, fill=(ERR if k_ == "L" else TURQ))
    text(s, 9.1, y - 0.03, 3.6, 0.35, (f"Press {k_} · {t_}" if k_ != "i" else t_), "h3")
    text(s, 9.1, y + 0.32, 3.6, 0.75, d_, "body", size=13.5)
btn = fast(s, 8.35, 5.2, 4.35, 0.75, GREEN, name="Open live demo button")
btn.click_action.hyperlink.address = DEMO
tf = btn.text_frame; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
r = p.add_run(); r.text = "▶  Open the live demo"; _style_run(r, dict(font=HEAD, size=18, color=WHITE, bold=True))
text(s, 8.35, 6.05, 4.35, 0.3, "Demos/3d_trench.html · works offline", "cap", align=PP_ALIGN.CENTER)
notes(s, "1:15. [Click the button.] This is a simulation I built, following the TTRA layout: the blue 40-inch pipe and the orange fiber at 2 o’clock. "
         "Left is underground; right is everything the control room learns from the fiber. "
         "I press E: an excavator digs. Every bucket strike makes a bright dot at one spot on the waterfall, like the real tests, and the system raises a digging alarm. "
         "Now L, a leak: water sprays, the hiss reaches the fiber, and a steady bright line appears. A few seconds later the wet soil cools, "
         "the temperature dips at the same spot, and the leak is confirmed at kilometre 37.42. [Return to slides.]")

# ================================================================ 9 · LIMITS AND TAKEAWAY
s = new(); frame(s, 9, "Limits and takeaway", "What can go wrong, and what to remember", dark=True)
pic(s, A / "matrix_green.png", 8.45, 3.75, h=2.85, name="FAST matrix")
lim = [("scissors", "Cable cut", "the fiber goes blind past the cut → units at both ends of each section"),
       ("warning", "False alarms", "soils differ along the route → 12 site tests to tune the classifier"),
       ("thermo", "Subtle leaks", "leak noise is weak and high-pitched → confirm with temperature")]
for i, (ic, t_, d_) in enumerate(lim):
    y = 1.75 + i * 1.0
    badge(s, ic, M, y, 0.55, fill=GREEN)
    text(s, M + 0.75, y - 0.04, 5.6, 0.35, t_, "bodyb", size=16, color=WHITE)
    text(s, M + 0.75, y + 0.3, 5.6, 0.6, d_, "body", size=13, color=BEIGE)
f = fast(s, 7.0, 1.7, 5.75, 1.75, GREEN, name="takeaway")
tf = f.text_frame; tf.margin_left = tf.margin_right = Inches(0.35); tf.word_wrap = True; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
p = tf.paragraphs[0]
r = p.add_run(); r.text = "Rayleigh scattering, a loss in Chapter 3, now guards 210 km of Saudi water line."
_style_run(r, dict(font=HEAD, size=21, color=WHITE, bold=True))
text(s, M, 4.85, 6.4, 0.6, [[("Beyond TTRA: ", dict(font=BODY_SB, color=YELLOW)),
                             ("the same technology was approved by Aramco for crude-oil pipelines (2020).", {})]],
     "body", size=13, color=BEIGE)
text(s, M, 5.55, 6.0, 0.5, "Thank you. ", "title", size=28, color=WHITE)
text(s, M, 6.35, 7.6, 0.5, "Sources: AP Sensing TTRA case study (2023) · AP Sensing / OGN, Aramco approval (2020) · Senior, Optical Fiber "
     "Communications, 3rd ed. · EE 420 lecture notes · title photo: Saudi Press Agency (SPA).", "cap", color=BEIGE)
notes(s, "0:40. Limits: a cable cut blinds the fiber beyond it, which is why units sit at both ends of sections. Different soils can cause false alarms, "
         "which is why they tested twelve sites. And leaks are subtle, so temperature confirms them. One thing to remember: Rayleigh scattering, "
         "the loss we studied in Chapter 3, now guards 210 km of Saudi water line. And the same technology is already approved for Aramco’s crude lines. Thank you.")

# ================================================================ HIDDEN BACKUPS (not shown in the talk or the PDF)
def backup(n, code, title):
    s = new(); frame(s, n, f"Backup {code} · for questions", title)
    s._element.set("show", "0")
    return s

s = backup(10, "B1", "Why the receiver is the hard part")
rows = [("Echo power", f"P ≈ {P_rx_dbm:.0f} dBm ≈ {P_rx*1e12:.0f} pW (70 km)"), ("Responsivity", "R = 0.9 A/W (InGaAs, 1550 nm)"),
        ("APD gain, excess noise", f"M = 10, F = M^0.7 ≈ {F:.1f}"), ("Dark current", "I_{d} = 1 nA"),
        ("Bandwidth", "B = 10 MHz (100 ns pulse)"), ("Load resistance", "R_{L} = 50 kΩ, T = 300 K")]
text(s, M, 1.7, 5.6, 0.4, "Inputs", "h2")
for i, (a_, b_) in enumerate(rows):
    y = 2.2 + i * 0.55
    text(s, M, y, 2.4, 0.45, a_, "body", size=14, color=MUTED)
    text(s, M + 2.45, y, 3.4, 0.45, b_, "bodyb", size=14)
text(s, 6.9, 1.7, 5.8, 0.4, "Per-pulse result (direct detection)", "h2")
res = [("Signal current", f"M·R·P = {Mg*Ip*1e9:.2f} nA"),
       ("Shot + dark noise", f"2q(I_{{p}}+I_{{d}})M²FB = {shot:.2e} A²"),
       ("Thermal noise", f"4kTB/R_{{L}} = {therm:.2e} A²"),
       ("SNR", f"≈ {SNR:.2f}  ({10*math.log10(SNR):.0f} dB)")]
for i, (a_, b_) in enumerate(res):
    y = 2.2 + i * 0.55
    text(s, 6.9, y, 2.1, 0.45, a_, "body", size=14, color=MUTED)
    text(s, 9.0, y, 3.75, 0.45, b_, "bodyb", size=14, color=(ERR if a_ == "SNR" else INK))
card(s, 6.9, 4.55, 5.85, 2.1)
text(s, 7.15, 4.68, 5.4, 1.95, ["One pulse from 70 km is buried under thermal noise.",
                                "DTS averages thousands of pulses (temperature changes slowly): 10,000 pulses → +40 dB.",
                                f"DAS mixes the echo with a strong local laser (coherent detection): i = 2R√(P_LO·P) ≈ {i_coh*1e6:.2f} µA "
                                f"with 1 mW, far above thermal noise."],
     "body", size=13, after=6)
notes(s, "Backup, Chapter 8 noise formulas. Representative values, not from the TTRA datasheet.")

s = backup(11, "B2", "Power budget for a 70 km unit")
cd = CategoryChartData()
cd.categories = ["Pulse into fiber", "Backscatter (−62 dB)", f"Round trip 2×70 km (−28 dB)", "Splices (≈ −1.8 dB)"]
cd.add_series("Power (dBm)", (20, -42, -70, round(P_rx_dbm, 1)))
ch = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, Inches(M), Inches(1.65), Inches(7.4), Inches(4.95), cd).chart
ch.has_legend = False; ch.font.name = BODY; ch.font.size = Pt(12); ch.font.color.rgb = rgb(INK)
ch.has_title = True; ch.chart_title.text_frame.text = "Signal level at each stage (dBm)"
_style_run(ch.chart_title.text_frame.paragraphs[0].runs[0], dict(font=BODY_SB, size=13, color=INK))
pl = ch.plots[0]; pl.gap_width = 70; pl.has_data_labels = True
pl.data_labels.number_format = '0.0" dBm"'; pl.data_labels.number_format_is_linked = False
pl.data_labels.position = XL_LABEL_POSITION.OUTSIDE_END
pl.series[0].format.fill.solid(); pl.series[0].format.fill.fore_color.rgb = rgb(TURQ)
pl.series[0].invert_if_negative = False
ya = ch.value_axis; ya.minimum_scale, ya.maximum_scale, ya.major_unit = -90, 30, 20
ya.has_major_gridlines = True; ya.major_gridlines.format.line.color.rgb = rgb("E3E6E6"); ya.format.line.fill.background()
ch.category_axis.tick_label_position = XL_TICK_LABEL_POSITION.LOW
text(s, 8.4, 1.75, 4.35, 0.4, "How to read it", "h2")
text(s, 8.4, 2.3, 4.35, 4.2, ["Launch 20 dBm (100 mW peak) after the EDFA.",
                              "Rayleigh backscatter for a 100 ns pulse is about 62 dB below the pulse (typical −82 dB for 1 ns, +20 dB for 100 ns).",
                              "Fiber loss counts twice: 0.2 dB/km out and back over 70 km, plus a splice every ~4 km.",
                              f"≈ {P_rx_dbm:.0f} dBm ≈ {P_rx*1e12:.0f} pW reaches the receiver: the input to B1."],
     "body", size=14, after=8)
notes(s, "Backup, Chapter 3 dB arithmetic and power budgeting. Representative values; circulator loss ignored.")
