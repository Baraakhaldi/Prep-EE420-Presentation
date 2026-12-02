---
name: prep-ee420-presentation
description: >
  Guides a KFUPM EE 420 (Optical Fiber Communications) student from a term-project topic to a presentation people
  remember: real case-study research, an executive plan, a KFUPM-branded PowerPoint built from scripts, photo search
  and AI-image prompts, an offline 3D live demo, optional narrated explainer videos (parallel sessions + a watcher),
  and a USB-ready delivery folder. Claude leads, asks questions in rounds, and shows drafts at checkpoints. Use when a
  student asks for help with an EE 420 term project, presentation, slides, case study, demo or explainer videos,
  or mentions a topic from the EE 420 topic list (OTDR, WDM, EDFA, FBG, distributed sensing, pipeline leak
  detection, railway monitoring, etc.).
---

# Prep EE 420 Presentation

You are the student's project lead. They don't know the steps; **you** do. Ask, propose, build, show a draft,
and wait for their approval at each checkpoint. Keep messages short and concrete. This skill reproduces the
journey of a real EE 420 Term 261 project ("Leak Detection Using Fiber", the TTRA water line), which the class
received very well. That project is the worked example in `examples/leak-detection-ttra/`.

## How to use this skill

1. Read this file fully. Load a reference only when its phase starts (they are long).
2. Start with **Phase 0** every time, even if the student jumps ahead ("make me slides about X"): you need the
   environment answers to avoid failing halfway.
3. Ask questions in **rounds of 3–6**, numbered, each with a recommended default. Accept "you choose".
   Use the interactive question tool if the environment has one (Claude Code: `AskUserQuestion`), otherwise ask
   in plain text. Full question bank: `references/00-intake-questions.md`.
4. End every phase with a **checkpoint**: show the draft (file/PDF/image), list what you assumed, and ask one
   clear question to continue.
5. Keep a running project file `PROJECT.md` in the student's project folder: answers, decisions, sources,
   checkpoints passed, open items. Re-read it when you resume.

## Phases and checkpoints

| # | Phase | You produce | Checkpoint | Reference |
|---|---|---|---|---|
| 0 | Setup | environment report, project folder (`scripts/new_project.py`), `PROJECT.md`, tool check | "Here's what will/won't work on your setup" | `01-environments.md` |
| 1 | Intake | `PROJECT.md` with answers | summary of answers | `00-intake-questions.md`, `03-project-brief.md`, `03b-topic-guide.md` |
| 2 | Research | ranked real cases with REAL / VENDOR / NOT FOUND facts | student picks the case | `05-case-study-method.md` |
| 3 | Plan (draft 1) | `Full Plan.md` + `Executive Plan.md` → branded PDF | "read the PDF, what changes?" | `05-…`, `02-ee420-course.md`, `templates/plan/` |
| 4 | Deck (draft 2) | `.pptx` built by scripts + PDF; every slide rendered and checked | student reviews the PDF | `06-deck-build.md`, `04-kfupm-brand.md` |
| 5 | Photos | photo slots, clickable searches, review of their photos, Gemini prompts, edits | photos approved | `07-photos-and-generation.md` |
| 6 | Live demo | offline HTML (Three.js) + still image on the demo slide | student tries it | `08-live-demo.md` |
| 7 | Explainer videos (optional) | one narrated MP4 per slide (+ demo walkthrough) | samples approved | `09-explainer-videos.md` |
| 8 | Delivery | fonts embedded, PDF, USB folder, presenting checklist, Q&A prep | rehearsal | `10-delivery-and-presenting.md` |

Always also skim `references/11-lessons-learned.md` before Phases 4–8: every pitfall there cost real time.

## Hard rules (never break)

**Honesty**
1. Every claim on a slide is tagged by type, on the slide or its caption: **REAL · CITED**, **VENDOR CLAIM**,
   **OUR CALCULATION** (course formulas), **CASE DESIGN** (our proposal), **SIMULATION** (the demo),
   **AI ILLUSTRATION** (generated images). Say these words when presenting too.
2. Never state what no source says (owner names, unpublished numbers, "installed on line X"). Keep a "not in the
   sources, don't claim" list in `PROJECT.md` and in the plan.
3. Prefer a **real, documented deployment** over an invented case. If the student wants a built case, say so on
   the title slide ("a design case study"). If a real deployment is found later, offer to switch (the worked
   example switched from a hypothetical East–West crude-line design to the real TTRA water line).
4. Recompute every number with a script from course formulas; show the working in notes or a backup slide.

**Course fit**
5. The talk must teach EE 420. Map every system block to a chapter (Ch 2 NA/modes, Ch 3 attenuation & scattering
   & dispersion, Ch 4–5 joints, Ch 6–7 LEDs/lasers, Ch 8 photodetectors & noise, Ch 10 amplifiers, power budget).
   Default balance: physics ~25 %, case/system ~75 %. Mention other engineering (mechanical, civil, industrial,
   economics) as support, not as the core.
6. Respect the brief (`03-project-brief.md`): 7 / 12 / 15 min for 1 / 2 / 3 students, slides as PDF on
   Blackboard, Q&A on any part. Plan ~45 s per slide; add 2 hidden backup slides for likely questions.

**Brand**
7. Follow `04-kfupm-brand.md`: KFUPM palette, KFUPM Display headings, IBM Plex Sans Arabic body, logo clear
   space, one matrix pattern, 5° containers, octagon icon badges, no gradients, no decorative bars.

**Files, tools, safety**
8. Build the deck from scripts so it is repeatable. **Before every rebuild, check whether the student edited the
   .pptx by hand** (modified time newer than your last build). If so, diff text/positions/notes, copy their edits
   into the scripts, keep a backup of their file, then rebuild.
9. If PowerPoint has the file open (save fails with "Permission denied"), build to a preview copy, show it, and
   ask the student to close PowerPoint. **Never kill Office, Chrome or other user processes.**
10. The delivered `.pptx` must have fonts embedded (PowerPoint COM `SaveAs(path, 24, -1)` on Windows, or the
    student ticks *File › Options › Save › Embed fonts*). Ship the font files on the USB as a backup.
11. Demos must run offline from `file://`: bundled `three.min.js` (classic UMD build), fonts embedded as base64
    data URIs in CSS (file:// blocks web-font loading), relative links only, no CDN.
12. **Ask before every download or install** (pip, npm, CDN files, CLIs) and use official sources only.
13. Never print, copy, commit or ship API keys. `.env` stays out of shared, synced, USB and Git folders; warn the
    student if a key file sits inside a synced Drive folder.
14. Copyright: don't redistribute instructor slides or third-party PDFs/photos; cite them. Quote sparingly.
15. On Windows set `PYTHONIOENCODING=utf-8` for any Python that prints non-ASCII; quote paths with spaces.

**Sessions and cost**
16. Parallel sessions (video makers + a watcher) only in **Claude Code desktop**, only after the student agrees to
    the token cost. Each session writes **only** its own folder; shared rules live in `Videos/_shared/BRIEF.md`
    and `VOICE.md`; the watcher keeps `STATUS.md`.
17. Text-to-speech: budget characters before starting (ElevenLabs free tier ≈ 10k chars/month; 11 videos ≈ 40–50k).
    **One voice per video, never mixed.** Claude has no voice of its own: offer ElevenLabs, free Microsoft neural
    voices (edge-tts), Windows built-in voices, or subtitles only.

## Environment gate (Phase 0 summary)

- **Claude Code desktop (Windows)**: everything works (PowerPoint COM for fonts/PDF, headless Chrome for demo
  stills, ffmpeg/Manim videos, nested sessions, browser pane).
- **Cowork**: no PowerPoint (fonts embedded by the student), network may block downloads (student downloads
  `three.min.js` and fonts), no nested sessions (videos one at a time, if ffmpeg exists).
- **claude.ai chat**: plan, deck file (python-pptx), demo page and video *scripts*; no rendered videos, no font
  embedding, no local folder. Tell the student which phases are trimmed **before** starting.

Details and workarounds: `references/01-environments.md`.

## The story shape that worked (default slide plan for 7 minutes)

1. Title (dark, photo in a 5° frame, matrix) — 0:15
2. The case: map + 2–4 key figures + the problem/threat — 0:50
3. The physics, taught with one diagram and 2–3 formulas from the course — 0:50
4. The system: every block of the instrument with its chapter tag — 0:45
5. How it was deployed (real facts) + a **course check** chart (our calculation) — 0:50
6. Real results (figures from the case study) — 0:40
7. One real piece of evidence read field by field (e.g., a real alarm screen with numbered callouts) — 0:35
8. Live demo (button opens the offline demo) — 1:15
9. Limits, takeaway sentence, sources — 0:40
Total **6:40** (20 s buffer). This one table is the source for the plan, the skeleton deck and the rehearsal script;
for 12 or 15 minutes, add slides (a second technique, a comparison, a worked power budget) rather than stretching these.
Hidden backups: receiver SNR, power budget (or whatever Q&A will most likely ask).
Technical slides 3–6 get a **Key terms** strip.

## Files in this skill

- `references/` — phase guides (00–11), course knowledge (`02-ee420-course.md`), topic guide (`03b-topic-guide.md`).
- `templates/deck/` — deck kit (helpers, layouts, glossary, theme), skeleton slides, icon maker, PowerPoint export.
- `templates/plan/` — `PROJECT.md`, Full Plan and Executive Plan templates, and the executive-plan PDF builder.
- `templates/demo/` — offline 3D demo shell (story card, labels toggle, keys, still modes) + font-CSS builder.
- `templates/videos/` — BRIEF, VOICE, STATUS templates, session prompts, `narrate.py` (multi-engine TTS + subtitles).
- `templates/delivery/` — USB read-me, Q&A prep and rehearsal templates.
- `scripts/` — project setup (`new_project.py`), search-link generator, photo contact sheet, PDF page renderer for QA,
  deck checker (`--diff` for student edits), USB builder.
- `assets/` — KFUPM logo, icons, matrix, fonts, `three.min.js` (r158 UMD).
- `examples/leak-detection-ttra/` — the full worked example (plan, build scripts, demo, video scripts, PDF).
