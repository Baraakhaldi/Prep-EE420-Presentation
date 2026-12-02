"""Builds build_deck.py for the TTRA version: shared helpers + physics/system slides from v1 + slides_ttra.py."""
import pathlib
B = pathlib.Path(__file__).resolve().parent
old = (B / "build_deck_eastwest_v1.py").read_text(encoding="utf-8")
new = (B / "slides_ttra.py").read_text(encoding="utf-8")

head = old[:old.index("# ---------------------------------------------------------------- numbers")]
tail = old[old.index("prs.save(OUT)"):]
ps = old[old.index("# ================================================================ 5 · PHYSICS"):
         old.index("# ================================================================ 7 · LIVE DEMO")]

def R(a, b):
    global ps
    assert a in ps, "MISSING: " + a[:80]
    ps = ps.replace(a, b)

R("# ================================================================ 5 · PHYSICS", "# ================================================================ 3 · PHYSICS")
R('frame(s, 5, "The physics"', 'frame(s, 3, "The physics"')
R("# ================================================================ 6 · INTERROGATOR", "# ================================================================ 4 · INTERROGATOR")
R('frame(s, 6, "The system"', 'frame(s, 4, "The system"')
R('("InGaAs APD", "≈ −65 dBm arrives", "Ch 8")', '("InGaAs APD", "≈ −72 dBm arrives", "Ch 8")')
R('"Buried sensing fiber\\n\\nup to ~55 km per channel"', '"Buried sensing fiber\\n\\n50–70 km per DAS unit"')
R('("≈ 0.3 nW", "echo from 55 km reaching the APD (Ch 8)")', '(f"≈ {NUM[\'PrxpW\']:.0f} pW", "echo from 70 km reaching the APD (Ch 8)")')
R('"A real DAS interrogator (ASN OptoDAS)"', '"AP Sensing DAS unit, the vendor used on TTRA"')
R('crop_to(PH / "06-recording-computer-1024x829.jpg", 3.15, 1.22, fy=0.45)', 'crop_to(PH / "ap_sensing_das_unit.jpg", 3.15, 1.22, fy=0.55)')
R("Only about 0.3 nanowatts comes back from 55 km", "Only about 67 picowatts comes back from 70 km")
R("This is the box in each pump station.", "This is the box in each substation.")

# --- key-terms strip on slides 3-4: move content up, add glossary
R('pic(s, A / "pulse_echo.png", M, 1.6, w=6.8,', 'pic(s, A / "pulse_echo.png", M, 1.6, w=6.5,')
R('box(s, x, 4.95, 3.86, 1.75, SOFT', 'box(s, x, 4.62, 3.86, 1.48, SOFT')
R('icon(s, ["pin", "target", "waves"][i], x + 0.25, 5.06, 0.32)', 'icon(s, ["pin", "target", "waves"][i], x + 0.25, 4.72, 0.32)')
R('text(s, x + 0.65, 5.08, 2.0, 0.3, q_', 'text(s, x + 0.65, 4.74, 2.0, 0.3, q_')
R('tag(s, x + 3.86 - 0.25 - tagw(ch_), 5.08, ch_)', 'tag(s, x + 3.86 - 0.25 - tagw(ch_), 4.74, ch_)')
R('text(s, x + 0.25, 5.45, 3.5, 0.5, f_', 'text(s, x + 0.25, 5.1, 3.5, 0.5, f_')
R('text(s, x + 0.25, 6.05, 3.5, 0.5, e_', 'text(s, x + 0.25, 5.66, 3.5, 0.4, e_')
R('notes(s, "0:50. We fire', 'glossary(s, GLOSS[3])\nnotes(s, "0:50. We fire')
R('yt, yb = 1.6, 3.65', 'yt, yb = 1.6, 3.45')
R('    stat(s, M + i * 2.95, 5.35, 2.75, v, l, vsize=28)', '    stat(s, M + i * 2.95, 5.08, 2.75, v, l, vsize=28)')
R('crop_to(PH / "ap_sensing_das_unit.jpg", 3.15, 1.22, fy=0.55), 9.55, 5.38, w=3.15, h=1.22',
  'crop_to(PH / "ap_sensing_das_unit.jpg", 3.15, 0.95, fy=0.55), 9.55, 5.08, w=3.15, h=0.95')
R('text(s, 9.55, 6.6, 3.15, 0.3, "AP Sensing DAS unit', 'text(s, 9.55, 6.05, 3.15, 0.2, "AP Sensing DAS unit')
R('notes(s, "0:50. This is the box', 'glossary(s, GLOSS[4])\nnotes(s, "0:50. This is the box')

out = head + new.replace("#@@PHYSICS_SYSTEM@@", ps) + "\n" + tail
(B / "build_deck.py").write_text(out, encoding="utf-8")
print("build_deck.py assembled", len(out))
