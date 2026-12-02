# Environments: what works where, and the workarounds

Decide the column in Phase 0 and tell the student which phases change. Don't fail halfway.

| Capability | Claude Code desktop (Windows) | Cowork | claude.ai chat |
|---|---|---|---|
| Read the student's Drive course folder | ✅ direct path (`G:\My Drive\...`) | ✅ if that folder is connected | ⚠️ student uploads files |
| Web research | ✅ | ✅ | ✅ |
| Build `.pptx` with python-pptx | ✅ | ✅ | ✅ (code execution → download) |
| Embed fonts + export PDF with real PowerPoint | ✅ COM automation | ❌ → student embeds fonts manually | ❌ → same |
| Render slides to images for QA | ✅ PowerPoint → PDF → PyMuPDF | ⚠️ LibreOffice (fonts approximate) | ⚠️ limited |
| Download Three.js / pip packages | ✅ after approval | ⚠️ may be blocked → student downloads | ❌ → demo uses a CDN link (needs internet in class) |
| Headless Chrome stills of the demo | ✅ | ⚠️ maybe | ❌ |
| Nested sessions (parallel videos + watcher) | ✅ | ❌ | ❌ |
| ffmpeg / Manim video rendering | ✅ (install if missing) | ⚠️ slow / maybe missing | ❌ → scripts only |
| TTS (ElevenLabs CLI, edge-tts, Windows SAPI) | ✅ | ⚠️ network-dependent | ❌ |
| Browser pane to test pages | ✅ (serve via local http server) | ❌ | ❌ |

## Claude Code desktop (recommended)

- **Permission mode**: auto-accept edits is fine; downloads still need the student's yes (hard rule 12).
- **PowerPoint COM** (PowerShell):
  ```powershell
  $pp = New-Object -ComObject PowerPoint.Application
  $p  = $pp.Presentations.Open($deck, $true, $false, $false)   # read-only, no window
  $p.SaveAs($pdf, 32)                                          # PDF
  $p.SaveAs($embeddedPptx, 24, -1)                             # pptx with fonts embedded
  $p.Close(); if ($pp.Presentations.Count -eq 0) { $pp.Quit() }
  ```
  Use Windows backslash paths with COM (forward slashes fail: "PowerPoint can't save ^0 to ^1").
  If `SaveAs` fails because the PDF is open in a viewer, export to a temp path and copy later.
  Execution policy may block `.ps1` files: run with `powershell -NoProfile -ExecutionPolicy Bypass -File x.ps1`.
- **Headless Chrome** for demo stills: `chrome --headless=new --disable-gpu --hide-scrollbars
  --user-data-dir=<scratch>\chrome_prof --window-size=1920,1080 --screenshot=<png> "file:///.../demo.html#still"`.
  `--disable-gpu` uses software WebGL and works. Use a separate `--user-data-dir` so the student's Chrome is untouched.
  Never `taskkill` Chrome.
- **Browser pane**: it can't open `file://` pages; serve the folder: add a `.claude/launch.json` entry running
  `python -m http.server <port> --directory <folder>`, then `preview_start`. Remove test viewport sizes after.
- **Nested sessions**: `start_session` (fresh context, full brief, `use_worktree: false` when the folder isn't a
  git repo). Each writes its own folder. A watcher session subscribes with `notify_when_idle`. See `09-explainer-videos.md`.
- **Remote Control**: a session started from a phone can't start new sessions; do that work yourself instead.

## Cowork

- No Windows desktop apps: tell the student to open the `.pptx` once in PowerPoint and save with
  *File › Options › Save › Embed fonts in the file* (all characters), then *Save As › PDF*.
- If downloads are blocked: ask the student to download `three.min.js` (cdnjs, three.js 0.158.0) and the fonts,
  and drop them in `Demos/lib/` and `Demos/assets/`.
- No nested sessions: make videos one at a time, or deliver scripts + slide images only.

## claude.ai chat

- Produce: research summary, `Full Plan.md`, the `.pptx` file (python-pptx in code execution), the demo as an HTML
  artifact (CDN Three.js), video scripts. Tell the student to embed fonts in PowerPoint and that the demo needs
  internet unless they download `three.min.js` and change the script tag.
- No local folder: keep all decisions in one message the student can save (`PROJECT.md` content).

## Install hints (ask first)

- Python packages: `pip install python-pptx pymupdf pillow numpy` (+ `edge-tts`, `elevenlabs` for videos).
- ffmpeg: `winget install Gyan.FFmpeg` (ask first). Manim is optional.
- ElevenLabs: `npx -y @elevenlabs/cli@latest onboard init` in the project folder → OAuth in the browser → key in
  `.env` (never read or print it; check with `onboard check`).

## Project folder layout (Phase 0)
Create it with `python <skill>/scripts/new_project.py "<folder>" --topic "<Topic>" --name "<Name>"` (Claude Code,
Cowork). In claude.ai chat there is no folder: deliver files one by one and keep `PROJECT.md` as a message.
```
<Project folder>/
  PROJECT.md                    answers, decisions, sources, checkpoints (templates/plan/PROJECT_template.md)
  <Topic> - Full Plan.md        working plan;  <Topic> - Executive Plan.md / .pdf  reader-facing summary
  Deck/_build/                  slides.py, deck_kit.py, export.ps1, make_icons.py (+ make_assets.py if needed)
  Deck/assets/                  logos, matrix, icons/, diagrams, cropped photos
  Deck/<Deck>.pptx · .pdf
  Demos/demo.html · lib/three.min.js · assets/fonts.css · assets/logo_negative.png
  Photos/                       the student's downloads, case-study PDFs, figure crops, _prompts.md
  Videos/_shared/               only if videos are chosen (Phase 7)
  USB Presentation/             built in Phase 8 by scripts/build_usb.ps1
```
Keep any `.env` (API keys) outside synced folders when possible; never inside `USB Presentation/` or Git.
