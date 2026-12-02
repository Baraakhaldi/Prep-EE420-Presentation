# Delivery and presenting (Phase 8)

## USB folder (`USB Presentation/`)
```
USB Presentation/
  Deck/<name>.pptx      fonts embedded (present this)
  Deck/<name>.pdf       backup (talk slides only)
  Demos/<demo>.html     + lib/three.min.js + assets/fonts.css + assets/logo_negative.png   (only what the page loads)
  Fonts (backup - install only if needed)/   KFUPM-*.otf, IBMPlexSansArabic-*.ttf
  READ ME FIRST.txt     steps for the classroom PC, demo keys, font fallback, last resort
```
Build with `scripts/build_usb.ps1 -Project <folder>`; it copies, checks that `.env` is absent, and prints the tree.
Verify **from the USB copy**: embedded fonts list, slide count, hidden slides, the demo hyperlink target
(`../Demos/<demo>.html`), and a headless render of the demo from the copied folder.
If the student saved their own version, diff it first and carry their edits in (rule 8).

## Classroom checklist (put it in the read-me)
1. Copy the whole folder; keep Deck and Demos side by side (relative link).
2. Open the .pptx; titles must show the KFUPM font (if not: install the backup fonts, right-click › Install).
3. Click the demo button; accept PowerPoint's link warning; F11 for full screen.
4. If the button fails: double-click the HTML directly. Last resort: present the PDF.

## Q&A prep (template: `templates/delivery/QA_prep_template.md`)
15–20 likely questions grouped by: physics (why Rayleigh, why 1550 nm, resolution vs pulse width), system (why APD,
why EDFA, range limits), case (what's real, what's not published), design choices (why combine sensors),
alternatives (FBG vs distributed), limits (cable cut, false alarms). Each answer ≤ 3 sentences + the lecture it
comes from. Link answers to the hidden backup slides.

## Rehearsal
A timed script from the speaker notes (`templates/delivery/rehearsal_template.md`): per slide time, the key sentence,
the demo cues. Rehearse twice with a timer; cut words, not slides.
