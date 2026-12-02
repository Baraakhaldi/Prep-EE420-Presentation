# Backup B1 (slide 9, hidden) · Why the receiver is the hard part

Explainer video for the hidden backup slide B1 of the EE 420 deck. It derives the single-pulse SNR of the
direct-detection receiver for a 70 km DAS unit with the Chapter 8 noise formulas, then explains the two ways real
systems get around it (averaging for DTS, coherent detection for DAS).

- Video: `backup_B1_receiver_snr.mp4` (1920×1080, 30 fps, burned-in subtitles) + `backup_B1_receiver_snr.srt`
- Voice: shared helper `Videos/_shared/narrate.py`, engine **fallback** = Microsoft **en-GB-RyanNeural** (edge-tts,
  rate −4 %), the whole video in this one voice. ElevenLabs (George) was kept for the main-talk videos because the
  shared credits were nearly used up (agreed with the watcher session).
- Values are representative textbook values (slide notes say so), **not TTRA datasheet values**. All results are
  "our calculation".
- Build: `src/build.py timeline | render | mux` (Manim 0.22, Python 3.12); narration text in `src/narration.py`,
  animation in `src/scenes.py`.

Total length: **5:33** (3 s intro card + narrated scenes + 2 s outro).

## Scenes

| # | Time | On screen |
|---|---|---|
| 0 | 0:00 | Intro card: KFUPM logo, title (3 s, no voice). |
| 1 | 0:03 | The real slide 9 (exported read-only from the .pptx); zoom to the title, highlight the per-pulse result column; tag "representative values". |
| 2 | 0:29 | The seven inputs appear one by one; a receiver schematic builds beside them (echo on the fiber → APD → load resistor R_L → amplifier, B = 10 MHz). |
| 3 | 1:16 | I_p = R·P = 0.9 × 66.8 pW ≈ 60 pA; × M = 0.60 nA; ⟨i_s²⟩ ≈ 3.6×10⁻¹⁹ A². A "mean-square currents" ledger starts with the signal bar. |
| 4 | 1:42 | 2q(I_p+I_d)M²FB; bar comparison I_p = 0.06 nA vs I_d = 1 nA (≈17×); full substitution → 1.70×10⁻¹⁸ A²; ledger bar ≈ 4.7 × signal. |
| 5 | 2:16 | 4k_BTB/R_L with substitution → 3.31×10⁻¹⁸ A² (largest ledger bar); then a plot of single-pulse SNR vs APD gain M (1–100): optimum M ≈ 19 gives only ≈ −10 dB; M = 10 gives −11 dB. |
| 6 | 2:54 | SNR fraction with numbers → 0.072 → 10 log₁₀ → −11 dB (red); a noise trace (2.2 nA rms) hides the 0.6 nA pulse; "two answers" badges. |
| 7 | 3:28 | SNR_N = N·SNR₁; animated averaging N = 1 → 10,000 (noise shrinks, then ×6 vertical zoom shows the echo); +40 dB → ≈ +29 dB; 10,000 ÷ 1.46 kHz ≈ 6.8 s; ✓ temperature, ✗ sound. |
| 8 | 4:02 | Echo + 1 mW LO → photodiode → beat; i ∝ |E_s+E_LO|² = R(P+P_LO) + 2R√(P_LO·P)cos(Δωt+φ); = 0.47 µA; log bars: 0.60 nA vs 1.8 nA thermal vs 0.47 µA (≈780×); "keeps the optical phase"; our-calculation card: LO shot noise dominates → SNR ≈ RP/(qB) ≈ 37 ≈ +16 dB; dB scale −11 → +16 dB. |
| 9 | 5:02 | Three tiles: the echo (67 pW, −11 dB), DTS (average 10,000, +40 dB), DAS (coherent, 0.47 µA); band "the receiver (Chapter 8) is the hard part". |
| – | 5:31 | Outro: KFUPM logo (2 s). |

## Narration (as subtitled; the voice reads numbers in words)

**1. Intro** (0:03)  
This is backup slide B1, kept hidden for questions. Its claim: in a 70 km DAS unit, the hard part is not the laser or the fiber. It is the receiver. We will prove it with the Chapter 8 noise formulas, step by step, using representative values, not TTRA datasheet values.

**2. Inputs** (0:29)  
The inputs. The echo from the far end of a 70 km unit is about −72 dBm, only 67 picowatts. That comes from backup B2. The detector is an InGaAs avalanche photodiode at 1550 nm, with R = 0.9 A/W. Gain M = 10, and excess noise factor F = M^x with x = 0.7, so F ≈ 5. Dark current 1 nA. A 100 ns pulse needs about 1/τ of bandwidth, so B = 10 MHz. And a 50 kΩ load at 300 K.

**3. Signal** (1:16)  
Step one: the signal. The photocurrent is I_p = R·P = 0.9 × 66.8 pW ≈ 60 pA. The avalanche gain multiplies it by 10: M·R·P ≈ 0.60 nA. Signal power goes as current squared: (0.60 nA)² ≈ 3.6 × 10⁻¹⁹ A².

**4. Shot** (1:42)  
Step two: shot and dark-current noise. For an APD: 2q(I_p + I_d)M²FB. Notice: the dark current, 1 nA, is about 17 times the photocurrent, 0.06 nA. At 70 km, dark current sets this term, not light. Plugging in gives ≈ 1.70 × 10⁻¹⁸ A², already almost five times the signal power.

**5. Thermal** (2:16)  
Step three: thermal noise in the load resistor, 4k_BTB/R_L ≈ 3.31 × 10⁻¹⁸ A². It is the biggest term. It does not depend on the light, and the avalanche gain does not multiply it. That is why we use an APD. But F grows like M^0.7, so shot noise grows like M^2.7, faster than the signal's M². So there is an optimum gain, and here even M = 10 is not enough.

**6. Snr** (2:54)  
Step four: SNR. Noise powers add: 3.6 × 10⁻¹⁹ / (1.70 + 3.31) × 10⁻¹⁸ ≈ 0.072, or −11 dB. In current terms: about 2.2 nA of noise against 0.6 nA of signal. One pulse from 70 km is buried in noise. So how do real systems work? Two answers.

**7. Averaging** (3:28)  
Answer one: averaging, used by DTS, distributed temperature sensing. Add N pulses: the signal adds in step, the random noise does not. SNR rises by a factor N. 10,000 pulses → +40 dB. Our −11 dB becomes about +29 dB. At 1.46 kHz, 10,000 pulses take about 7 seconds: fine for slow temperature, useless for sound.

**8. Coherent** (4:02)  
Answer two: coherent detection, used by DAS. The echo is mixed with a strong local oscillator laser, P_LO = 1 mW. The detector squares the total field, so a beat term appears: i = 2R√(P_LO·P) ≈ 0.47 µA. That is nearly 800 times the APD signal, and far above the 1.8 nA of thermal noise. The beat also keeps the optical phase, which DAS needs to measure strain. Honest note, our calculation: the LO adds its own shot noise, which then dominates. The single-pulse SNR becomes ≈ R·P/(qB) ≈ 37, about +16 dB. From −11 dB to +16 dB, in one pulse, with no averaging.

**9. Summary** (5:02)  
To sum up: 67 pW from 70 km. Direct detection gives SNR ≈ 0.07, −11 dB. DTS averages: 10,000 pulses, +40 dB. DAS uses coherent detection with a 1 mW local oscillator. That is why the receiver, Chapter 8, is the hard part.

## Number check (recomputed independently; same formulas as `Deck/_build/slides_ttra.py`)

| Quantity | Slide 9 | Recomputed | OK? |
|---|---|---|---|
| Echo power P | ≈ −72 dBm ≈ 67 pW | −71.75 dBm = 66.8 pW | ✓ |
| F = M^0.7 | ≈ 5.0 | 5.012 | ✓ |
| I_p = R·P | – | 60.2 pA | – |
| Signal current M·R·P | 0.60 nA | 0.602 nA | ✓ |
| Signal power (M I_p)² | – | 3.62×10⁻¹⁹ A² | – |
| Shot + dark 2q(I_p+I_d)M²FB | 1.70×10⁻¹⁸ A² | 1.702×10⁻¹⁸ A² (dark part 1.61×10⁻¹⁸, photon shot only 9.7×10⁻²⁰) | ✓ |
| Thermal 4k_BTB/R_L | 3.31×10⁻¹⁸ A² | 3.314×10⁻¹⁸ A² | ✓ |
| SNR | ≈ 0.07 (−11 dB) | 0.0721 (−11.4 dB) | ✓ |
| Averaging 10,000 pulses | +40 dB | ×10⁴ = +40 dB → 721 (+28.6 dB) | ✓ |
| Coherent beat 2R√(P_LO·P), 1 mW | ≈ 0.47 µA | 0.465 µA | ✓ |

**No number mismatches with the slide.** Two points the slide simplifies (both said in the video as "our calculation"):

1. "Buried under thermal noise": thermal noise is the largest term (3.31 vs 1.70 ×10⁻¹⁸ A²), but the shot term is
   almost all **dark-current** noise (I_d = 1 nA is ~17× I_p), so it is thermal + dark current together.
2. "Far above thermal noise" (coherent): true (0.47 µA vs 1.8 nA rms thermal), but the 1 mW LO brings its own shot
   noise 2qR·P_LO·B ≈ 2.9×10⁻¹⁵ A², which then dominates. Single-pulse heterodyne SNR ≈ R·P/(qB) ≈ 37 ≈ +16 dB
   (up from −11 dB). If asked "what limits coherent detection?", the answer is LO shot noise (plus, in real DAS,
   Rayleigh fading and laser phase noise, not covered on the slide).

Extra (our calculation, shown in scene 5): with these inputs the best APD gain is M ≈ 19
(from 0.7·a·M^2.7 = 2·⟨i_T²⟩), and even then the single-pulse SNR is only ≈ −10 dB.
