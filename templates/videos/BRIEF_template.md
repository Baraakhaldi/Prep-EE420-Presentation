# Explainer videos: shared brief (read this first)

<!-- Claude: fill every <…>. Copy to <project>/Videos/_shared/BRIEF.md. Each video session reads only this file,
     VOICE.md and its own slide, so everything a session needs must be here. -->

Owner: <Student name>, EE 420 (Optical Fiber Communications), KFUPM, Term <nnn>. <Individual / pair / trio> term project:
**"<Talk title>"**: <one sentence: the technology and the real case>.

## What each video is for
One narrated video per slide that **explains that slide in depth**, so <Student> (and team-mates) can study it and
answer questions. These are study videos, not the <7>-minute talk. Be **very explanatory**: teach the idea, the
physics and the numbers step by step for an EE student who took the course but forgot the details.
Typical length **2–5 minutes** (longer is fine when the content needs it).

## Pipeline (for each video)
1. **Context**: the slide image `Videos/_shared/slide_images/slide_NN.png`, its speaker notes, and its numbers in
   `Deck/_build/slides.py` (the `NUM` dictionary is the single source of every number).
2. **Script**: `script.md`, narration split into scenes, each with what is on screen and the source of each fact.
3. **Visuals**: show the real slide and **highlight or zoom** the part being discussed; add animations and diagrams
   that go beyond the slide (<e.g. a pulse travelling down the fiber, a dB budget filling in>). Manim, HTML/canvas
   frames, matplotlib or PIL are all fine. Installed skills that may help: <manim-study-videos, concept-summary-video>.
4. **Voice**: only through `Videos/_shared/narrate.py`, following `VOICE.md` (one voice per video).
5. **Render**: MP4 1920×1080, 30 fps, AAC audio, burned-in subtitles and a sidecar `.srt`.

## Output
Write **only** inside your own folder `Videos/slide_NN_<short-name>/`: `script.md`, `slide_NN_<short-name>.mp4`,
`slide_NN_<short-name>.srt`, and `src/` with your build scripts. Everything in `Deck/`, `Demos/`, `Photos/` and
`Videos/_shared/` is **read-only** for you: if you find a bug there, report it, don't fix it.
Large temporary files go to your scratchpad, not the (synced) project folder.

## Look and feel (KFUPM brand)
- Colours: Turquoise `#115F66` (dominant), Green `#009767`, Beige `#ECE0C7`; secondary Sand `#AA8C6D`,
  Yellow `#F0BA4F`, Blue `#71B8D4`; alert red `#DE5E5E` only for alarms/faults. White or turquoise backgrounds.
- Fonts: headings **KFUPM** (Bold/Black), body **IBM Plex Sans Arabic** (installed on this PC; files in
  `<path to skill>/assets/fonts/`).
- Logo: `Deck/assets/logo_negative.png` (white, on turquoise) and `logo_primary.png` (turquoise, on white). Keep clear
  space; never stretch or recolour.
- Motif: 5° slanted "FAST" containers, octagon icon badges; icons in `Deck/assets/icons/`.
- Ready-made diagrams: `Deck/assets/<…>`. Real case figures: `Photos/<…>`.
- Intro card (3 s): logo + "EE 420 · Slide N · <title>". Outro (2 s): logo.
- Subtitles: white text on a dark turquoise box, never over the slide's logo or source line.

## Facts: accuracy rules (important)
Main source: <citation of the case study, with year>. Also `<project>/<plan file>.md`.
- **Real (cited):** <bullet list of every fact from the source that videos may state>.
- **Our calculations (say "our calculation"):** <each derived number with its formula>.
- **Simulation:** the live demo `Demos/<demo>.html` is a simulation, not real data; always say so.
- **Never claim** (not in any source): <list: owner names, accuracies, false-alarm rates, … that are unknown>.
- Course links: <Ch N (topic) for each idea>. Course slides: `<path>` (match the course's notation).

## When done
Report: file paths, durations, the voice engine used, and anything you could not do.
