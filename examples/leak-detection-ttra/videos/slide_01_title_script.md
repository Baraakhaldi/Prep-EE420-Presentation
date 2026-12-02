# Slide 1 · A Fiber That Listens to a 210 km Water Line

Explainer video for **slide 1** of the EE 420 deck · length 2:55 · narrator: ElevenLabs George JBFqnCBsd6RMkjVDRZzb / eleven_v4 (see `Videos/_shared/VOICE.md`).

Sources: slide 1 of the deck and its speaker notes (`Deck/_build/slides_ttra.py`); facts from the AP Sensing TTRA case study (2023). The ~10 m spacing is our calculation (Δz = cτ/2n for a 100 ns pulse).

**0:00 · Intro card** — KFUPM logo + “EE 420 · Slide 1 · …” (3 s).

## Scene 1 · title (0:03)

**On screen:** The real slide 1, full screen; the camera slowly pushes in on the title, then on the subtitle line.

**Narration:** This is the title slide of my EE 420 term project: A Fiber That Listens to a 210 km Water Line. It is a case study of a real system in Saudi Arabia, the TTRA water transmission system, which carries desalinated water from Taif, through Abu Raka, to Al Baha. Along about 210 km of buried pipe, one optical fiber listens for two things: diggers that could hit the pipe, and leaks.

## Scene 2 · why_water (0:34)

**On screen:** Animated cross-country sketch: Red Sea and desalination plant on the left, a pipe climbing into the mountains to Taif; then the hazards appear: an excavator strikes the pipe, and a leak sprays out of sight further up the line.

**Narration:** Why a water line? On this line, the water is desalinated at Shoaiba on the Red Sea coast and pumped inland, up into the mountains around Taif. One excavator bucket can break the pipe, and the cable beside it. And a slow leak can run under the ground without anyone seeing it.

## Scene 3 · das (0:55)

**On screen:** Diagram: an interrogator box at the left end of a buried fiber running beside the pipe. A laser pulse travels down the fiber, small echoes come back, and microphone markers light up along the fiber. A shaking spot changes its echo.

**Narration:** The answer is DAS: distributed acoustic sensing. In one sentence: a laser fires short pulses into an ordinary fiber, the glass scatters a tiny echo back from every point, and when the ground shakes, the echo from that exact point changes. The arrival time of an echo tells us where, and the change in the echo tells us what. So the whole fiber behaves like thousands of microphones in a row. With a 100 ns pulse, our calculation gives one “microphone” about every 10 m, and there are no electronics in the ground at all. And the physics is pure EE 420: Rayleigh scattering, which Chapter 3 treats as a loss, becomes the signal.

## Scene 4 · outline (1:41)

**On screen:** All eight slides appear as thumbnails in a 4 × 2 grid; each one lifts and gets a turquoise frame as it is described.

**Narration:** The talk has eight slides. Slide 2 introduces the TTRA line and the threat it faces. Slide 3 is the physics: how a pulse and its echo give a position, and how sound and heat change the echo. Slide 4 walks through the interrogator, where every block is a chapter of the course: the laser, the modulator, the amplifier, the circulator and the photodetector. Slide 5 shows how the system was really deployed on TTRA, with a course check on how fast the fiber can listen. Slide 6 shows real results from the case study, and slide 7 is a live demo: a simulation I built that follows the TTRA layout. Slide 8 closes with the limits, and the one thing to remember.

## Scene 5 · rules (2:30)

**On screen:** Three slanted tags appear: REAL · CITED (green), OUR CALCULATION (yellow), SIMULATION · NOT REAL DATA (beige), each with a one-line meaning; then slide 2 fades in as a preview of the next video.

**Narration:** One rule runs through the whole deck. Facts from AP Sensing’s 2023 case study are marked as real and cited. Numbers that I computed with the course formulas are marked as our calculation. And the demo is always called a simulation, never real data. With that, let's start with the line itself.

**2:53 · Outro** — KFUPM logo (2 s).
