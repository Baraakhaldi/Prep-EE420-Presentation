# Slide 4 · The interrogator — narration script

Voice: ElevenLabs "George" (`eleven_v4`), per `Videos/_shared/VOICE.md`. Numbers marked *our calculation* come from `Deck/_build/slides_ttra.py`; everything else about TTRA is from the AP Sensing case study (2023).

Intro card (3 s): KFUPM logo + "EE 420 · Slide 4 · The interrogator". Outro (2 s): logo.

## 01 · The box in each substation  (26 s)

**On screen:** Full slide 4. A glowing dot travels the signal path: top row → buried fiber → echo arrow → bottom row → SCADA. Chapter tags pulse.

**Narration:**

Slide 4 opens the box. Every DAS unit on the TTRA line is an interrogator: a box in a substation that sends light into the buried fiber and listens to what comes back. Follow the signal around the diagram: out along the top row, into the fiber, and back along the bottom row. And look at the tags under the blocks: almost every block is a chapter of EE 420.

## 02 · DFB laser: narrow linewidth, coherence, 1550 nm  (52 s)

**On screen:** Zoom on the DFB block. Then: DFB cavity with a Bragg grating → single narrow spectral line vs a broad multimode spectrum; a pulse with many scatterers whose echoes add as phasors (coherent sum); fiber loss vs wavelength with the 1550 nm minimum.

**Narration:**

It starts with a DFB laser, a distributed feedback laser from Chapters 6 and 7. A Bragg grating built along the active region reflects only one wavelength, so the laser runs in a single longitudinal mode, with a very narrow linewidth. Why does that matter? Inside one pulse, many tiny scatterers send light back at the same time, and their echoes interfere. That interference pattern is what DAS measures, and it only stays stable if the light is coherent over the whole pulse. Narrow linewidth means long coherence length, so a tiny strain from a sound wave visibly changes the pattern. The wavelength is 1550 nm: the lowest-loss window of silica fiber, about 0.2 dB/km, from Chapter 3.

## 03 · Pulse modulator: τ sets the resolution  (36 s)

**On screen:** Zoom on the modulator. A continuous wave is gated into pulses of width τ. Δz = cτ/2n is worked out for 100 ns (≈ 10.2 m) and 20 ns (≈ 2 m); a bar shows pulse energy shrinking with τ.

**Narration:**

Next, the pulse modulator chops the continuous light into short pulses, 20 to 100 ns long. The pulse width τ sets the spatial resolution: Δz = cτ / 2n. With τ = 100 ns and n ≈ 1.468, Δz ≈ 10.2 m (our calculation). The 2 is there because the light goes to the scatterer and back. Shorter pulses give finer resolution, but they carry less energy, so the echo is weaker.

## 04 · EDFA: boost to ~20 dBm, and ASE  (45 s)

**On screen:** Zoom on the EDFA block. Erbium energy levels: 980 nm pump up, fast decay, stimulated emission at 1550 nm. Small pulse in → big pulse out labelled 20 dBm = 100 mW peak. ASE shown as a noisy floor.

**Narration:**

So the pulse is boosted by an erbium-doped fiber amplifier, an EDFA, from Chapter 10. A pump laser at 980 or 1480 nm excites the erbium ions, and the passing 1550-nm pulse stimulates them to release that energy into it. The pulse leaves at about 20 dBm: 100 mW of peak power. The price is ASE, amplified spontaneous emission: some ions decay on their own, that light is amplified too, and it adds a noise floor. And we cannot raise the power forever: too much, and nonlinear effects in the fiber distort the pulse.

## 05 · Circulator: one fiber, two directions  (21 s)

**On screen:** Zoom on the circulator. A three-port circulator: port 1 → port 2 (to the fiber), port 2 → port 3 (to the receiver). The pulse goes out; the echo is steered to the detector.

**Narration:**

The circulator is a three-port, one-way device. Light entering port 1 leaves port 2, into the sensing fiber. Light coming back into port 2 leaves port 3, toward the receiver. So one fiber carries both directions, and the strong outgoing pulse never hits the sensitive detector.

## 06 · The buried fiber: Rayleigh echo and z = ct/2n  (30 s)

**On screen:** Zoom on the green fiber panel. A pulse travels along the fiber; small Rayleigh echoes return from every metre. The echo-vs-time trace decays, and a vibration at one spot changes the echo there; z = ct/2n converts time to position.

**Narration:**

Now the pulse travels down the buried fiber: 50 to 70 km per DAS unit on TTRA. As it goes, Rayleigh scattering, the loss we met in Chapter 3, sends a tiny fraction back from every metre. The echo's arrival time t gives the position: z = ct / 2n. When digging or a leak shakes the ground, the fiber at that spot is strained, the echo from that spot changes, and the interrogator notices.

## 07 · Why only ~67 pW comes back (dB chain)  (53 s)

**On screen:** A dB staircase builds step by step: +20 dBm → −42 dBm (backscatter −62 dB) → −70 dBm (fiber 2 × 70 km × 0.2 dB/km = 28 dB) → ≈ −72 dBm (splices ≈ 1.8 dB). Then −72 dBm is converted to ≈ 67 pW.

**Narration:**

But how much light actually comes back? Let's follow it in decibels. This is our calculation. The pulse enters the fiber at +20 dBm. Only a tiny fraction is scattered back toward us: for a 100-ns pulse, about 62 dB below the pulse. Then the fiber loss counts twice, out and back: 0.2 dB/km × 70 km × 2 = 28 dB. Add about 1.8 dB for a splice every 4 km, and the round trip costs about 30 dB. 20 − 62 − 30 ≈ −72 dBm. That is only about 67 pW. We launched 100 mW, and get back more than a billion times less.

## 08 · InGaAs APD: responsivity, gain, and the SNR problem  (57 s)

**On screen:** Zoom on the APD block. Band-gap cut-offs: silicon stops near 1.1 µm, InGaAs reaches 1.65 µm, with 1550 nm marked. Avalanche multiplication cascade. Chain: I = R·P ≈ 60 pA → × M = 10 → 0.6 nA; F = M^x; single-pulse SNR ≈ 0.07 (−11 dB) → coherent detection + averaging.

**Narration:**

That whisper reaches an InGaAs avalanche photodiode, from Chapter 8. Why indium gallium arsenide? Silicon's band gap is too wide to absorb 1550-nm light. InGaAs absorbs it well. Its responsivity is about 0.9 A/W, so 67 pW gives only about 60 pA of photocurrent. The avalanche gain M, about 10, multiplies that current, but adds excess noise: F = M to the power x. Even so, our calculation gives a single-pulse signal-to-noise ratio of only about 0.07, or −11 dB. That is why DAS interrogators mix the echo with a strong local laser, coherent detection, and average many pulses. Backup slide B1 has the numbers.

## 09 · ADC: one sample per metre  (29 s)

**On screen:** Zoom on the ADC block. The echo trace is sampled every ≈ 10 ns (≈ 1 m of fiber). Each pulse becomes one row; rows stack into a waterfall: distance across, time down.

**Narration:**

The ADC turns the photocurrent into numbers. One sample per metre means one sample about every 10 ns, because light needs about 10 ns to go one metre into the fiber and come back. So one pulse on a 70-km fiber gives about 70,000 samples, and every new pulse adds another row. Stack the rows and you get the waterfall: distance across, time down.

## 10 · DSP & classifier: what kind of sound?  (29 s)

**On screen:** Zoom on the DSP block. An illustrative waterfall (not real data) with three signatures: a fixed, continuous line (leak), repeated bright dots at one spot (digging), a slanted moving track (vehicle). TTRA rule: intrusion = large low-frequency vibration; leak = high-frequency signal + temperature change.

**Narration:**

The DSP watches each metre over many pulses. How its echo changes in time is a vibration signal, like a microphone at every metre. The classifier then asks: what kind of sound is this? On TTRA, intrusion means large, low-frequency vibration, and a leak means a high-frequency signal plus a temperature change. So the system can tell a leak from a digger from a passing vehicle.

## 11 · SCADA alarm, and the whole loop  (27 s)

**On screen:** Zoom on the SCADA block: an alarm card (type · time · location) goes to the control room. Back to the full slide; the blocks light up in order as a recap.

**Narration:**

Finally, the alarm, with its type, time and location, goes to SCADA in the control room, so a team can be sent before the bucket hits the pipe. That is the whole loop: laser, pulse, amplifier, circulator, fiber, detector, digitiser, classifier, alarm. On the next slide: how six of these boxes were really deployed along 210 km.
