# Explainer videos — shared brief (read this first)

Owner: Baraa, EE 420 (Optical Fiber Communications), KFUPM, Term 261. Individual term project:
**"A Fiber That Listens to a 210 km Water Line"** — fiber-optic Distributed Acoustic Sensing (DAS) for intrusion and
leak monitoring on Saudi Arabia's **TTRA water transmission system** (Taif → Abu Raka → Al Baha, ~210 km).

## What each video is for
One narrated video per slide that **explains that slide in depth**, so Baraa (and a classmate) can study it and answer
questions. These are study/explainer videos, not the 7-minute talk itself. Be **very explanatory**: teach the idea,
the physics and the numbers step by step, assuming an EE student who has taken the course but forgot details.
Typical length **2–5 minutes** per video (longer is fine when the content needs it).

## Pipeline (for each video)
1. **Context**: read the slide (PDF page image), its speaker notes and numbers in `Deck/_build/slides_ttra.py`
   (and `Deck/_build/build_deck_eastwest_v1.py` for slides 3–4, which are copied from it via `assemble.py`).
2. **Script**: write `script.md` — narration split into scenes, each with what is on screen.
3. **Visuals**: show the real slide and **highlight/zoom** the part being discussed; add animations and diagrams that
   go beyond the slide (e.g., a pulse travelling down a fiber, the echo time → distance, a dB budget filling in).
   Manim, HTML/canvas captured to frames, or matplotlib are all fine. Two installed skills may help:
   `concept-summary-video` and `manim-study-videos`.
4. **Voice**: ElevenLabs-quality text-to-speech if available to you (look for an ElevenLabs/TTS tool or connector;
   Magnific `audio_tts` or Higgsfield `generate_audio` are alternatives). **Voice consistency:** if
   `Videos/_shared/VOICE.md` exists, use exactly the provider + voice it names. If it does not exist, choose a calm,
   clear English narrator voice and **create VOICE.md** with provider, voice name/ID and settings, so the other
   sessions match you.
5. **Render**: MP4, 1920×1080, 30 fps, voice + burned-in or sidecar subtitles (`.srt`).

## Output
Write **only** inside your own folder: `Videos/slide_XX_<short-name>/` containing
`script.md`, the final `slide_XX_<short-name>.mp4`, `slide_XX_<short-name>.srt`, and a `src/` folder with your
build scripts/assets. Do **not** edit anything in `Deck/`, `Demos/`, `Photos/` (read-only for you).
Large temporary files go to your scratchpad, not Google Drive.

## Look and feel (KFUPM brand)
- Colors: Turquoise `#115F66` (dominant), Green `#009767`, Beige `#ECE0C7`; secondary Sand `#AA8C6D`,
  Yellow `#F0BA4F`, Blue `#71B8D4`; alert red `#DE5E5E` only for leaks/alarms. White or turquoise backgrounds.
- Fonts: headings **KFUPM** (Bold/Black), body **IBM Plex Sans Arabic**. Files:
  `G:\My Drive\All About Designing\KFUPM NEW Identity\KFUPM Font\` and `...\IBM\` (both installed on this PC).
- Logo: `Deck/assets/logo_negative.png` (white, for turquoise) and `logo_primary.png` (turquoise, for white).
  Keep clear space around it; don't stretch or recolor.
- Motif: 5° slanted ("FAST") containers, octagon icon badges. Icons: `Deck/assets/icons/*_turq.png|*_white.png`.
- Ready-made diagrams: `Deck/assets/` (ttra_map, ttra_layout, pulse_echo, spectrum, cross_section, waterfall,
  demo_still, matrix_green). Real case-study figures: `Photos/TTRA case study (AP Sensing 2023)/`.
- Intro card (3 s): KFUPM logo + "EE 420 · Slide N · <title>". Outro (2 s): logo.

## Facts — accuracy rules (important)
Source: AP Sensing, "Water Transmission System – TPI & Leak Detection, Saudi Arabia", case study 2023 (ed. 2025),
PDF in `Photos/TTRA case study (AP Sensing 2023)/`. Also `Pipeline Leak Detection - Full Plan.md`.
- **Real (case study):** ~210 km; new 40-in section Taif → Abu Raka joined to the existing line to Al Baha; water
  from Shoaiba desalination; 6 single-channel AP Sensing N5200A DAS units (50 and 70 km ranges) in 4 substations;
  one single-mode fiber per unit in a 72-fiber non-metallic cable in a duct at 2 o'clock, 15–30 cm from the pipe;
  2 SmartVision servers → owner's SCADA via Modbus TCP/IP; intrusion = large low-frequency vibration; leaks = high-
  frequency signal + temperature change (DTGS); 12 digging tests; real trenching, jackhammering, asphalt breaking,
  road works detected and verified.
- **Our calculations (say "our calculation"):** n ≈ 1.468; Δz = cτ/2n ≈ 10.2 m for 100 ns; z = ct/2n; 70 km round
  trip ≈ 685 µs → ≤ 1.46 kHz pulse rate → sound up to ≈ 0.73 kHz (50 km: ≈ 1.02 kHz); round-trip loss 70 km ≈ 30 dB;
  echo ≈ −72 dBm ≈ 67 pW; single-pulse direct-detection SNR ≈ 0.07 (−11 dB) → coherent detection/averaging.
- **Simulation:** the live demo (`Demos/3d_trench.html`) is a simulation, not real data — always say so.
- **Never claim** (not in any source): owner name, unit split per substation, Abu Raka exact location, detection
  distance, location accuracy, false-alarm rate.
- Course links: Ch 2 (NA, modes), Ch 3 (attenuation, Rayleigh scattering ∝ λ⁻⁴, bending), Ch 4–5 (joints, splices),
  Ch 6–7 (lasers, DFB), Ch 8 (photodetectors, APD, noise, SNR), Ch 10 (EDFA, Raman). Course decks:
  `G:\My Drive\KFUPM\Terms\Term 261\EE420\Course Content\` (read to match the course's notation).

## When done
Report: file paths, durations, the voice used, anything you could not do. If you need a GPU, the `vast-gpu` skill is
available (Baraa approved its use); prefer CPU when it is enough.
