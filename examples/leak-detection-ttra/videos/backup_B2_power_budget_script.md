# Backup B2 (slide 10, hidden) · Power budget for a 70 km unit

Explainer video for the hidden backup slide B2 of the EE 420 deck. It builds the optical power budget of a 70 km DAS
unit stage by stage as an animated waterfall (launch → Rayleigh backscatter → round-trip fiber loss → splices),
converts dBm ↔ watts, and explains why fiber loss counts twice. Its result (≈ −72 dBm ≈ 67 pW) is the input to B1.

- Video: `backup_B2_power_budget.mp4` (1920×1080, 30 fps, burned-in subtitles) + `backup_B2_power_budget.srt`
- Voice: shared helper `Videos/_shared/narrate.py`, engine **fallback** = Microsoft **en-GB-RyanNeural** (edge-tts,
  rate −4 %), the whole video in this one voice (ElevenLabs credits kept for the main-talk videos).
- **Representative values, not TTRA datasheet values** (said in the video). Circulator/connector losses ignored.
- Build: `src/build.py timeline | render | mux` (Manim 0.22, Python 3.12); narration in `src/narration.py`,
  animation in `src/scenes.py`.

Total length: **4:49** (3 s intro card + narrated scenes + 2 s outro).

## Scenes

| # | Time | On screen |
|---|---|---|
| 0 | 0:00 | Intro card: KFUPM logo, title (3 s, no voice). |
| 1 | 0:03 | The real slide 10 (exported read-only from the .pptx); highlight "≈ −72 dBm ≈ 67 pW reaches the receiver", then the chart; tag "representative values". |
| 2 | 0:33 | P_dBm = 10 log₁₀(P / 1 mW); ladder 0 dBm = 1 mW, +20 dBm = 100 mW, −70 dBm = 100 pW; card "multiply in watts → add in dB" (×100 = +20 dB, ×1/1000 = −30 dB); band P_rx = P_launch − Σ losses. |
| 3 | 1:06 | Waterfall axes (dBm); launch bar grows to +20 dBm (100 mW); note: too much peak power → nonlinear effects → launch ceiling. |
| 4 | 1:27 | Pulse travelling in a fiber with small back-arrows (Rayleigh, Ch 3); −82 dB for 1 ns (SMF, 1550 nm); 1 ns = 0.1 m vs 100 ns = 10.2 m of fiber scattering at once; 10 log₁₀(100) = +20 dB → −62 dB; backscatter bar drops 20 → −42 dBm (≈ 63 nW). |
| 5 | 2:17 | 0–70 km fiber: a pulse goes out (−14 dB), the echo comes back (−14 dB), tag "counts twice"; 2 × 0.2 × 70 = 28 dB; bar drops −42 → −70 dBm (100 pW). |
| 6 | 2:58 | Fiber with a splice tick every 4 km; 70/4 ≈ 17.5 × 0.05 dB, crossed twice → 1.75 dB; small bar to −71.75 dBm; green receiver bar (≈ −72 dBm, 67 pW); brace "fiber + splices ≈ 30 dB". |
| 7 | 3:36 | P = 1 mW × 10^(−71.75/10) = 6.7×10⁻¹¹ W ≈ 67 pW; log power axis from 100 mW to 67 pW with arrow "−91.75 dB = ÷ 1.5 billion"; note: circulator and connector losses not included. |
| 8 | 4:11 | Full waterfall + table (+20 dBm, −62, −28, −1.75 dB → ≈ −72 dBm ≈ 67 pW); highlight the biggest loss (backscatter) and the doubled fiber loss; tag "→ input to backup B1". |
| – | 4:47 | Outro: KFUPM logo (2 s). |

## Narration (as subtitled; the voice reads numbers in words)

**1. Intro** (0:03)  
This is backup slide B2: the power budget for a 70 km DAS unit. It answers one question: how much light actually comes back to the receiver from the far end of the fiber? We will build the answer stage by stage, like a waterfall, using Chapter 3 decibel arithmetic. These are representative values, not TTRA datasheet values, so every result here is our own calculation.

**2. Dbm** (0:33)  
First, a quick refresher. dBm is power relative to one milliwatt: P(dBm) = 10·log₁₀(P / 1 mW). So 0 dBm is 1 mW, 20 dBm is 100 mW, and −70 dBm is 100 picowatts. The trick: in decibels, multiplying by a gain or a loss becomes simple adding and subtracting. So a budget is just a starting power minus a list of losses.

**3. Launch** (1:06)  
Stage one: the launch. After the EDFA, the probe pulse enters the fiber at 20 dBm, 100 mW of peak power. Why not more? Very high peak power causes nonlinear effects in the fiber, so the launch power is capped.

**4. Backscatter** (1:27)  
Stage two: Rayleigh backscatter. The same Rayleigh scattering from Chapter 3 sends a tiny part of the pulse back toward the sender. For standard single-mode fiber at 1550 nm, a typical backscatter level is −82 dB for a 1 ns pulse. A longer pulse lights up a longer piece of fiber at once, so more light scatters back. 100 ns is 100 times longer: 10·log₁₀(100) = +20 dB. So the backscatter is −82 + 20 = −62 dB below the pulse. 20 dBm − 62 dB = −42 dBm, about 63 nanowatts. That is the echo before any travel loss.

**5. Roundtrip** (2:17)  
Stage three: fiber loss. At 1550 nm, the fiber loses about 0.2 dB per km. Here is the key idea: the loss counts twice. The pulse travels 70 km out to the far end, losing 14 dB. Then the backscattered echo travels 70 km back, losing another 14 dB. Round trip: 2 × 0.2 dB/km × 70 km = 28 dB. −42 − 28 = −70 dBm, or 100 picowatts.

**6. Splices** (2:58)  
Stage four: splices. A long cable is joined from reels, here assumed every 4 km. 70 / 4 ≈ 17.5 splices at about 0.05 dB each, and again crossed twice. 2 × 17.5 × 0.05 = 1.75 dB. That takes us to −71.75 dBm, about −72 dBm. Together, fiber and splices cost about 30 dB for the round trip.

**7. Watts** (3:36)  
Now convert back to watts: P = 1 mW × 10^(−71.75/10) ≈ 6.7 × 10⁻¹¹ W ≈ 67 pW. From 100 mW out to 67 pW back is a total loss of 91.75 dB, a factor of about 1.5 billion. We ignored the circulator and connector losses, so the real echo is a little weaker still.

**8. Summary** (4:11)  
To sum up: launch 20 dBm, backscatter −62 dB, round-trip fiber −28 dB, splices −1.75 dB. By our calculation, about −72 dBm, or 67 picowatts, reaches the receiver. The biggest single loss is the backscatter itself, and fiber loss counts twice because the light goes out and comes back. This 67 pW is the input to backup B1, where we see why detecting it is so hard.

## Number check (recomputed independently; same formulas as `Deck/_build/slides_ttra.py`)

| Stage | Slide 10 | Recomputed | OK? |
|---|---|---|---|
| Launch | 20 dBm (100 mW peak) | 20 dBm = 100 mW | ✓ |
| Backscatter, 100 ns | −62 dB (−82 dB @ 1 ns + 20 dB) | −82 + 10 log₁₀(100) = −62 dB → −42 dBm = 63 nW | ✓ |
| Fiber, round trip | −28 dB (2 × 0.2 dB/km × 70 km) | 28 dB → −70 dBm = 100 pW | ✓ |
| Splices | ≈ −1.8 dB (chart label), "a splice every ~4 km" | 2 × (70/4) × 0.05 dB = 1.75 dB → −71.75 dBm | ✓ (slide rounds to 1.8) |
| At receiver | ≈ −72 dBm ≈ 67 pW (chart bar −71.8 dBm) | −71.75 dBm = 66.8 pW | ✓ |
| Total loss launch → echo | – | 91.75 dB = factor 1.5 × 10⁹ | – |
| Round-trip fiber + splices | (BRIEF: ≈ 30 dB) | 29.75 dB | ✓ |

**No number mismatches with the slide.** Notes: the splice loss per splice (0.05 dB) is in the deck code but not
printed on the slide; 17.5 splices is the code's 70/4 (a real 70 km run with 4 km reels has 17). 1 ns of pulse
occupies Δz = c·τ/2n ≈ 0.10 m of fiber (n = 1.468), 100 ns ≈ 10.2 m, matching the deck's 10.2 m resolution.
