# Prep EE 420 Presentation: a Claude skill

A Claude skill that leads a KFUPM **EE 420 (Optical Fiber Communications)** student from a term-project topic to a
presentation people remember: a real case study, an executive plan, a KFUPM-branded PowerPoint, photos and AI image
prompts, an offline 3D live demo, optional narrated explainer videos, and a USB-ready folder.

It reproduces the journey of a real Term 261 project, *"A Fiber That Listens to a 210 km Water Line"* (fiber-optic
leak and intrusion detection on Saudi Arabia's TTRA water line), which is included as a worked example.

Claude leads: it asks questions in short rounds, proposes defaults, builds a draft, and stops at a checkpoint for
your approval before the next phase.

| Phase | What you get |
|---|---|
| 0 · Setup | What will and won't work in your Claude environment |
| 1 · Intake | Your answers in `PROJECT.md` (topic, team size, time, style, voice, …) |
| 2 · Research | Ranked real deployments, every fact marked real / vendor claim / not found |
| 3 · Plan | `Full Plan.md` + a branded Executive Plan PDF |
| 4 · Deck | A KFUPM-branded `.pptx` built by scripts, every slide rendered and checked |
| 5 · Photos | Photo slots, clickable searches, review of your downloads, Gemini prompts |
| 6 · Live demo | An offline 3D HTML demo opened from the demo slide |
| 7 · Videos (optional) | One narrated explainer video per slide, made by parallel sessions + a watcher |
| 8 · Delivery | Fonts embedded, PDF, USB folder, Q&A prep, rehearsal script |

## Install

**Claude Code (recommended: everything works, including PowerPoint export and parallel video sessions)**

```powershell
git clone https://github.com/Baraakhaldi/Prep-EE420-Presentation "$HOME\.claude\skills\prep-ee420-presentation"
```

Then open Claude Code in an empty folder for your project and say, for example:
*"Help me with my EE 420 term project on railway monitoring."*

**claude.ai or Cowork:** download this repository as a ZIP (Code › Download ZIP) and upload it under
Settings › Capabilities › Skills. These environments can't run PowerPoint or parallel sessions, so the skill tells
you at the start which steps are trimmed (see `references/01-environments.md`). If the upload is refused for size,
delete `examples/` from the ZIP first.

## What your computer needs (the skill checks and asks before installing anything)

| For | Needs |
|---|---|
| Deck | Python 3.10+, `pip install python-pptx pymupdf pillow` |
| Fonts embedded + PDF | Microsoft PowerPoint on Windows (otherwise you tick *Embed fonts* yourself) |
| Demo stills, plan PDF | Google Chrome or Microsoft Edge |
| Videos (optional) | `ffmpeg`; a voice: ElevenLabs (paid credits), `pip install edge-tts` (free), or the built-in Windows voice (free, offline) |
| Fonts | KFUPM and IBM Plex Sans Arabic: included in `assets/fonts/`; install them on your PC (right-click › Install) |

## What's inside

```
SKILL.md                    the instructions Claude follows (phases, hard rules, checkpoints)
references/                 phase guides 00–11, the EE 420 course distilled (02), the topic guide (03b)
templates/deck/             deck_kit.py (brand helpers), slides_skeleton.py, export.ps1, make_icons.py
templates/plan/             PROJECT, Full Plan and Executive Plan templates, exec_plan_builder.py (Markdown → PDF)
templates/demo/             demo_shell.html (offline Three.js demo), make_fonts_css.py
templates/videos/           BRIEF / VOICE / STATUS templates, session prompts, narrate.py (3 voice engines)
templates/delivery/         USB read-me, Q&A prep and rehearsal templates
scripts/                    new_project.py, search_links.py, photo_contact_sheet.py, render_pages.py,
                            check_deck.py, build_usb.ps1
assets/                     KFUPM logo, icons, matrix pattern, fonts, three.min.js (r158 UMD)
examples/leak-detection-ttra/   the worked example: plan, build scripts, demo, video scripts, final PDF
```

## Rules the skill keeps (short version)

- **Honest labels** on every claim: REAL · CITED, VENDOR CLAIM, OUR CALCULATION, CASE DESIGN, SIMULATION,
  AI ILLUSTRATION. Nothing a source doesn't say goes on a slide.
- **Teach the course:** every block of the system is tied to an EE 420 chapter and a formula with a worked number.
- **KFUPM brand** throughout (palette, KFUPM and IBM Plex fonts, logo clear space, 5° containers).
- **Asks before** every download, install, or token-heavy step (parallel sessions, paid voice).
- **API keys** never leave your `.env`; never copied to USB or Git.

## Notes

- EE 420 only for now. Course content is distilled from the Term 261 course; instructor slide decks are **not**
  included. Check numbers and topic lists against your own term's material.
- The worked example contains the student's own deck PDF, which shows cited figures from the AP Sensing TTRA case
  study (2023) for teaching purposes.
- Fonts: IBM Plex Sans Arabic is under the SIL Open Font License 1.1; the KFUPM typeface and logo belong to KFUPM
  and are included for KFUPM students' coursework. See `assets/fonts/FONTS.md`.
