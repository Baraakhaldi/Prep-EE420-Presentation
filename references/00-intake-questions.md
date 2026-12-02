# Intake question bank

Ask in rounds. Number the questions, give a recommended default for each, accept "you choose". Never ask a
question whose answer you can find yourself (read the brief, the folder, the topic list first). Record every
answer in `PROJECT.md`. Rounds 4–7 are asked **when their phase starts**, not at the beginning.

## Round 0 · Setup (always first)
1. **Where are you running me?** Claude Code desktop · Cowork · claude.ai chat · not sure (I'll check).
   *Check yourself when possible: tool names like `Bash`/`PowerShell` + `mcp__ccd_*` ⇒ Claude Code desktop.*
2. **Your computer:** Windows · Mac · other. Is **Microsoft PowerPoint** installed? Chrome or Edge?
3. **Where should the project live?** Your course folder on Google Drive (give the path) · a new folder I create.
4. **KFUPM brand files:** are the fonts installed (KFUPM Display, IBM Plex Sans Arabic)? *(If not: I'll use the
   copies in this skill and show you how to install them — right-click › Install, no admin needed.)*
5. **Course files:** path to your EE 420 folder (slides, assignments), or "use the skill's notes".
6. **Permissions (Claude Code):** may I install Python packages and download libraries when I ask? Which
   permission mode are you in? *(Recommended: auto-accept edits; I still ask before each download.)*

→ Checkpoint: "On your setup these phases work: … These need you to do X by hand: … These are skipped: …"

## Round 1 · The project
7. **Your topic** — from the list (show it, from `03b-topic-guide.md`) or your own (needs instructor approval)?
8. **Individual or team?** If team: how many, and which part is yours? *(7 / 12 / 15 min for 1 / 2 / 3.)*
9. **Dates:** slide PDF deadline and presentation day.
10. **Language** of slides and talk: English · Arabic · both.
11. **The one sentence** you want people to remember? *(Or: I'll propose three.)*
12. **Classmates' topics** near yours? *(I'll keep your angle distinct — e.g., OTDR, distributed sensing and
    power-cable DTS overlapped with pipeline leak detection.)*

## Round 2 · The case study
13. **Real or built?** A real, documented deployment *(recommended)* · a design case built on real facts ·
    a hypothetical scenario.
14. **Where?** Saudi Arabia · GCC · anywhere · a specific company/project you have in mind.
15. **Industry:** oil & gas · water · power · transport · buildings · medical · telecom · other.
16. **How realistic must numbers be?** Course-level estimates are fine · as close to the real system as sources allow.
17. **Engineering scope:** optics/EE only · also mechanical, civil, industrial, economics *(recommended: all, EE-led)*.
18. **Balance** physics vs. case: default 25/75. Change?
19. **Must include / must avoid** (a lecture the instructor stressed, a company you like, a topic to stay away from)?

→ After research (Phase 2), come back with:
> "I found these real cases: **A** (best fit because …), **B**, **C**. For each: what's real and cited, what's
> only a vendor claim, and what isn't published. Which one should the talk follow?"

## Round 3 · The deck (start of Phase 4)
20. **Length:** slides (default ≈ 1 per 45 s → 8–9 for 7 min) + hidden backup slides (default 2).
21. **Style:** strict KFUPM brand *(recommended)* · KFUPM colours, freer layout.
22. **Speaker notes:** word-for-word script · bullet cues. *(default: bullet cues + one key sentence per slide)*
23. **Key-terms strip** on technical slides? *(default yes)*
24. **Title:** I propose three · you have one.
25. **Will you edit the .pptx yourself?** *(If yes, I diff your edits before every rebuild — always.)*

## Round 4 · Photos (Phase 5, after the deck draft)
26. These are the **photo slots** I need (usually 3–5: title mood photo, equipment photo, installation photo,
    evidence figure…). Do you want to **search yourself** with my clickable links · **let me search** free/stock
    libraries · **generate** them?
27. **Image generator:** Gemini · another (which) · none.
28. **AI images** are fine only if labelled "AI illustration" — OK?
29. Put everything in `Photos/` (any names) and say "done". I'll review each: use as-is / small fix / regenerate
    (with a ready prompt), and redraw any infographic myself.

## Round 5 · Live demo (Phase 6)
30. **Live demo?** 3D interactive *(what the worked example used)* · 2D animation · none.
31. **Which events?** I'll propose two that show your physics (e.g., digging vs leak; a strain step on an FBG;
    a channel dropping in WDM).
32. **Presenting device:** your laptop · classroom PC (unknown) → I build fully offline either way.
33. **May I download Three.js** (~650 KB from cdnjs) for offline use? *(Skip if the skill's `assets/three.min.js` is present.)*

## Round 6 · Explainer videos (Phase 7, optional)
34. **Videos?** one per slide (+ a demo walkthrough) · key slides only · none.
35. **Voice:** ElevenLabs (account? plan/credits?) · free Microsoft neural voice (edge-tts) · Windows built-in
    voice (offline) · no voice, subtitles only. *(Claude has no voice of its own.)*
36. **If ElevenLabs credits run out:** switch to the free voice automatically (per whole video) · stop and ask me.
37. **Parallel sessions + a watcher** (faster, more tokens) · one at a time.
38. **Length:** 2–5 min per video *(default)* · shorter.

## Round 7 · Delivery (Phase 8)
39. **USB folder** (deck with embedded fonts, PDF, demo, font backups, read-me)? *(default yes)*
40. **Q&A prep sheet** (15–20 likely questions with answers tied to lectures)?
41. **Rehearsal script** timed to your limit, with demo cues?

## Follow-up questions you'll often need
- "Which version is the one you saved?" — when the .pptx changed outside your build (diff before deciding).
- "Close PowerPoint so I can save?" — when the file is locked.
- "Typo check: '…' — fix it?" — never silently change the student's own wording.
- "This photo has a watermark / is AI-made / shows the wrong thing — replace it?"
