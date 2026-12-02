# Lessons learned (each cost real time once)

## Content and story
- **Look for a real deployment before designing a hypothetical one.** The first plan (East–West crude line) was a
  design; the student asked "has this been implemented?" and the honest answer forced a switch to the documented
  TTRA line. Do the search in Phase 2, not after the deck.
- **Students will ask "can we just say it's real?"** — no; explain the Q&A risk and offer the stronger framing.
- **Explain the demo in an executive summary** before showing it; the student said "I don't understand the demo"
  until it was explained as "left = underground, right = what the control room sees".
- **Fewer events, clearer demo**: the vehicle event added confusion and was removed.
- **Key terms on technical slides** were requested by the student after the first draft — add them by default.
- **One slide reading a real figure field by field** (numbered callouts) impressed the class.
- Too many search links overwhelm ("so much keywords"): give 1–3 per photo slot.

## Deck build
- python-pptx text in a fixed box doesn't auto-shrink: render and check every slide; shorten definitions to one line.
- Two definitions per row at 10.5 pt fit ~45 characters in a 3.5" column.
- `PermissionError` = PowerPoint has the file open → preview build, ask to close; never kill it.
- The student edits the deck between your builds (title, captions, "Thank you.") → diff before rebuilding.
- Keep their wording even with a typo; ask before fixing.
- COM `SaveAs` needs backslash paths; a PDF open in a viewer blocks overwrite (export to temp, copy later).
- PowerShell `.ps1` blocked by execution policy → `-ExecutionPolicy Bypass -File`.
- Windows console `cp1252` crashes on `→`, `≈`, Arabic → `PYTHONIOENCODING=utf-8`.
- Fonts: the family names in PowerPoint are `KFUPM`, `KFUPM Black`, `IBM Plex Sans Arabic`,
  `IBM Plex Sans Arabic SemiBold` (the SemiBold/Medium cuts are separate families).

## Demo
- `file://` blocks web fonts → base64 data-URI `fonts.css`.
- ES-module Three.js doesn't load from `file://` → UMD `three.min.js`.
- The browser pane can't open `file://` → serve with `python -m http.server`.
- Headless Chrome: `--disable-gpu` works for WebGL stills; GPU/SwiftShader flags hung. Use a separate
  `--user-data-dir`. **Never `taskkill` Chrome** (it closed the student's browser once).
- A label anchored behind the camera never shows; check anchors per camera preset.
- `requestAnimationFrame` timestamps can go backwards when you step frames manually → clamp `dt ≥ 0`.
- A `mesh()` helper called with positions on the wrong function put rocks at the origin — check object positions
  in a still render.
- Classifier thresholds: count separate strong hits for "rhythmic", fraction-on-time for "steady", and smooth
  scores over time to avoid flicker; test events alone and together.

## Videos and sessions
- A session can create `VOICE.md` before you do; if you change the voice, message **all** sessions and say which
  videos must be regenerated.
- Budget TTS credits up front; let low-priority videos (hidden backups) use the free voice.
- Sessions report bugs in shared files (the demo) — fix them yourself; they must not edit shared folders.
- Remote Control sessions can't start new sessions; do that work in the lead session.
- Watcher logs can be ahead of the real clock; trust file timestamps.

## Delivery
- Build the USB folder from the latest build **and** the student's saved edits.
- `.env` (API key) in a synced Drive folder: warn; never copy it to USB or Git.
