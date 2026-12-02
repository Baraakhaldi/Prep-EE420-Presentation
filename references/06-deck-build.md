# Building the deck (Phase 4)

## Setup (once per project)
`python <skill>/scripts/new_project.py "<project folder>" --topic "<Topic>" --name "<Name>"` creates the folder
layout (see `01-environments.md`) and copies everything the deck needs: `Deck/_build/slides.py` (the skeleton, with
`DECK_NAME` and the footer filled in), `deck_kit.py`, `export.ps1`, `make_icons.py`, and the brand files from the
skill's `assets/brand/` into `Deck/assets/`. Without the script, copy those by hand to the same places; the
skeleton finds `Deck/assets` and `Photos/` relative to its own folder.

## Pipeline
```
Deck/
  _build/
    deck_kit.py        helpers: styles, text(), box(), fast(), tag(), octa(), badge(), card(), stat(), pic(), crop_to(),
                       glossary(), frame(), notes(), arrow(), theme patch   (copy from templates/deck/)
    slides.py          the slides for this project (start from templates/deck/slides_skeleton.py)
    make_assets.py     diagrams/maps rendered from SVG with headless Chrome (topic-specific)
    make_icons.py      line-icon set (only if new icons are needed)
    export.ps1         PowerPoint: embed fonts + export PDF (templates/deck/export.ps1)
  assets/  (logo, icons, matrix, diagrams, cropped photos)
  <Deck>.pptx  <Deck>.pdf
```
Build (from `Deck/_build`): `python slides.py` → `powershell -NoProfile -ExecutionPolicy Bypass -File export.ps1 -Deck ..\<Deck>.pptx`.
`export.ps1` opens the pptx read-only, saves the PDF, saves a font-embedded copy to temp and moves it over the
original. Result: one `.pptx` (fonts embedded) and one `.pdf`.

python-pptx is used (not pptxgenjs) because it runs anywhere Python runs and edits are easy to diff. Fonts are
named in the XML (`KFUPM`, `KFUPM Black`, `IBM Plex Sans Arabic`, `IBM Plex Sans Arabic SemiBold`), and the theme
fonts/colours are patched after saving so PowerPoint's pickers show the brand.

## Slide types that worked (see `examples/leak-detection-ttra/build/slides_ttra.py`)
- **Title** (dark): logo top-left, kicker, title in KFUPM Black 44 pt, subtitle, name/ID/instructor, photo in a 5°
  frame top-right, green matrix bottom-right.
- **Case** slide: redrawn map (SVG → PNG; never paste a watermarked web map) + 2–4 stat callouts with icon badges +
  cards for "source" and "threat"; tag `REAL · CITED`.
- **Physics** slide: one diagram (pulse & echo trace) + one spectrum/mechanism diagram + three formula cards
  ("Where is it?", "How sharp?", "What changes?") each with a chapter tag.
- **System** slide: block diagram, blocks with icons, each tagged with its chapter; arrows; sensing-fiber box; three
  stats; a real equipment photo.
- **Deployment + course check**: real layout schematic (tag REAL) + a native XY chart computed in Python (tag
  COURSE CHECK · OUR CALCULATION) + a "why it fits" card.
- **Results**: real figures from the case study, a "detected and verified" card, real screenshot.
- **Evidence read field by field**: one real figure enlarged, numbered octagon badges on outlined regions, a
  numbered explanation list, a takeaway card. (Students loved this — it shows you understood the real system.)
- **Demo** slide (beige): still image of the demo in a 5° frame, 2–3 "Press X" steps, a green 5° button
  hyperlinked to `../Demos/<demo>.html` (relative), caption "simulation, not real data".
- **Limits + takeaway** (dark): 3 limits with icon badges, takeaway sentence in a green 5° box, "Thank you", sources.
- **Hidden backups**: `slide._element.set("show", "0")` — not shown in the talk or the PDF; jump to them in Q&A.
- **Key-terms strip** on technical slides (`glossary(slide, items)`), 4–6 terms, one line each.

## Layout rules
- 13.333 × 7.5 in (16:9), margins 0.6 in, content between y = 1.5 and 6.2 in (key-terms strip 6.25–6.89,
  footer at 6.98).
- Body ≥ 13 pt, captions ≥ 10 pt, titles 32 pt; left-align body; one message per slide.
- Native charts (python-pptx `add_chart`), then `style_chart(chart, x_title=..., y_title=...)`: Plex text, quiet
  beige gridlines, axis titles; brand colour on the series; no legend for one series.
- Greek letters and some symbols (τ, Δ, λ, μ, superscripts) exist in neither brand font. `text()`, `tag()` and
  `add_runs()` put them in their own run in **Cambria Math** automatically, so formulas render the same everywhere.
  Add runs through these helpers, never with a raw `add_run()` that skips the fallback.
- Photos: always `crop_to(path, w, h)` to the box aspect (never stretch). Use 5° frames for hero photos.
- Every number on a slide comes from the script (`NUM` dict) so text, charts and notes agree.

## QA (every build)
1. Export PDF with PowerPoint; render pages with PyMuPDF at 110 dpi (`scripts/render_pages.py`).
2. Look at **every** changed slide image: text overflow, overlaps, labels colliding, tags covering things, captions
   touching the footer, wrapped definitions, numbers split from units.
3. `python scripts/check_deck.py <pptx>`: slide count, hidden slides, embedded fonts, hyperlink targets, notes present.
   Before Phase 6 a missing `Demos/` target is only a warning ("demo not built yet").
4. Fix in the script, rebuild, re-render only what changed. Two or three rounds is normal.

## Speaker notes
Start each with the target time ("0:50.") then the spoken script. Keep total ≤ the time limit minus 15 s; the
default 9-slide story in SKILL.md totals 6:40 for a 7-minute talk.
Notes say the honesty words aloud ("this is our calculation", "a simulation I built").

## When the student edits the .pptx
1. Compare modified times. If the .pptx is newer than your last build, **diff before rebuilding**: per slide,
   compare shape text, names, positions/sizes, and notes against a fresh build (`scripts/check_deck.py --diff`).
2. Copy their edits into `slides.py` (keep their exact wording — point out typos, don't silently fix them).
3. Back up their file to the scratchpad, rebuild, show the result, and list which of their edits you carried over.

## File locked by PowerPoint
`PermissionError` on save ⇒ build to a preview path (`OUT = scratch/preview.pptx`), export it, show it, and ask the
student to close PowerPoint. Never kill PowerPoint. A `~$<name>.pptx` lock file in the folder means it is open.
