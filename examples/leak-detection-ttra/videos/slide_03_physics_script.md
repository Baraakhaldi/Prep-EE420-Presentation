# Slide 3 · Light that echoes inside the glass

Explainer video for **slide 3** of the EE 420 deck · length 9:39 · narrator: ElevenLabs George JBFqnCBsd6RMkjVDRZzb / eleven_v4 (see `Videos/_shared/VOICE.md`).

Sources: slide 3 and its notes (the “5 · PHYSICS” section of `Deck/_build/build_deck_eastwest_v1.py`), Senior, Optical Fiber Communications (Ch 2, 3, 6–8, 10), AP Sensing TTRA case study (2023). Our calculations (n = 1.468, c = 3×10⁸ m/s): z(250 µs) = 25.5 km; Δz(100 ns) = 10.2 m; pulse length in glass 20.4 m; 102 m of fiber per µs of echo time; (1550/850)⁴ ≈ 11; ΔL = λ/2n ≈ 0.53 µm for one full cycle of round-trip phase; Raman shift ≈ 13 THz → ≈ 1450 / 1660 nm; Brillouin shift ≈ 11 GHz ≈ 0.09 nm.

**0:00 · Intro card** — KFUPM logo + “EE 420 · Slide 3 · …” (3 s).

## Scene 1 · overview (0:03)

**On screen:** The real slide 3, full screen; outlines move over the three parts: pulse-and-echo diagram (left), scattering spectrum (right), three formula cards (bottom).

**Narration:** Slide 3 is the heart of the project: how a plain glass fiber becomes a sensor. It has three parts. On the left, a laser pulse and its echo, with the trace it produces. On the right, the spectrum of the light that the glass scatters back. And at the bottom, three cards that answer three questions: where is it, how sharp is it, and what changes. We will build each one step by step.

## Scene 2 · fiber (0:31)

**On screen:** Animated fiber: core n₁ inside cladding n₂, a ray zig-zagging by total internal reflection; then the speed readout v = c/n ≈ 2.04×10⁸ m/s and a light dot running along the ray; tag “≈ 20 cm every nanosecond”.

**Narration:** Start with the fiber from Chapter 2: a glass core with refractive index n₁, inside a cladding with a slightly lower index, n₂. Light is guided by total internal reflection. Inside the glass, light is slower than in vacuum: it moves at c/n. With a group index of about 1.468, that is about 2 × 10⁸ m/s. Or, easier to remember: about twenty centimetres every nanosecond.

## Scene 3 · rayleigh (1:03)

**On screen:** Close-up of the core filled with tiny frozen-in density specks. A pulse passes; each speck sends small wavelets in all directions. Most leave the core; a few point backwards and are guided back (green arrows). Label: “the loss becomes the signal”.

**Narration:** Now look inside the glass. Glass is a frozen liquid: as it cooled, tiny random variations in density and composition were frozen in, much smaller than the wavelength of light. Each of these tiny variations scatters a little of the passing light, in all directions. That is Rayleigh scattering. In Chapter 3, Rayleigh scattering is a loss. At 1550 nm it is the main reason a fiber loses about 0.2 dB/km. Most of the scattered light escapes from the core. But a small fraction is scattered backwards, at angles the core can still guide, and it travels all the way back to the laser end. That backscatter is our signal. The loss becomes the signal.

## Scene 4 · lambda4 (1:51)

**On screen:** Plot of relative Rayleigh scattering ∝ λ⁻⁴ from 800 to 1700 nm; markers at 850 nm and 1550 nm with the ratio ≈ 11× (our calculation).

**Narration:** Rayleigh scattering is proportional to 1/λ⁴. It is the same physics that makes the sky blue: short wavelengths scatter far more. Going from 850 to 1550 nm, our calculation shows the scattering drops by about 11 times. That is why long systems work at 1550 nm, the lowest-loss window.

## Scene 5 · pulse_echo (2:16)

**On screen:** Main animation: an interrogator fires a 100 ns pulse (yellow) along the fiber; green echo arrows return from every point; below, the received power trace builds in real time against echo time, decaying with distance.

**Narration:** Now the measurement. The interrogator fires one short laser pulse, here 100 ns long, into the fiber. As the pulse travels, every piece of glass it passes sends a tiny echo back. So the receiver does not get a single echo. It gets a continuous stream, a trace that keeps arriving for as long as the pulse is inside the fiber. Echoes from near the start arrive first. Echoes from far away arrive later, and weaker, because they crossed more lossy fiber, both ways.

## Scene 6 · position (2:51)

**On screen:** Derivation card: round trip 2z = (c/n)·t → z = c·t/2n. Then the worked example line by line: t = 250 µs → c·t = 75 000 m → ÷ 2n = 2.936 → z ≈ 25 545 m ≈ 25.5 km, with a marker moving to 25.5 km on a 0–70 km fiber.

**Narration:** So the arrival time tells us the position. An echo that arrives at time t has travelled out to the point z and back again: a total distance of two z. Light covers that distance at c/n. So 2z = (c/n)·t, and z = c·t / 2n. The 2 is there because the light goes there and back. Worked example from the slide: an echo arrives 250 µs after the pulse left. c·t = 3 × 10⁸ × 250 × 10⁻⁶ = 75 000 m. Divide by 2n = 2.936: z ≈ 25 545 m, so 25.5 km. A handy rule of thumb: every microsecond of echo time is about 102 m of fiber.

## Scene 7 · resolution (3:51)

**On screen:** The pulse drawn as a 20.4 m bar sliding along the fiber; the stretch heard at one instant (half the pulse, 10.2 m) is shaded. Then Δz = c·τ/2n with the numbers; two events 5 m apart blur into one bump, two events 15 m apart give two bumps.

**Narration:** Next question: how sharp is that position? The pulse is not a point. A 100 ns pulse is about 20.4 m long inside the glass. At any instant, the receiver hears the echoes of a whole stretch of fiber added together. Because of the round trip, that stretch is half the pulse length. So the spatial resolution is Δz = c·τ / 2n. For τ = 100 ns: 3 × 10⁸ × 100 × 10⁻⁹ = 30 m, and 30 / 2.936 ≈ 10.2 m. Two events closer than about ten metres blur into one. Further apart, they show up as two separate spots. The trade-off: a shorter pulse gives a sharper resolution, but it carries less energy, so the echo is weaker and noisier. That is the receiver problem of Chapter 8.

## Scene 8 · trace (4:52)

**On screen:** Back to the real slide, zoomed on the trace: the straight dB slope, the splice step, the Fresnel peak at the fiber end and the pink “leak noise” band are highlighted in turn.

**Narration:** Put together, echo power against distance is the classic OTDR trace from Chapter 3. On a dB scale it is a straight line going down. Its slope is twice the fiber attenuation, because the light pays the loss on the way out, and again on the way back. A splice adds a small step down, from Chapters 4 and 5. And at the far end, the glass-to-air interface gives a sharp Fresnel reflection peak. The pink band marks where a leak, or a digger, changes the echo. A normal OTDR cannot see that. DAS can. Here is how.

## Scene 9 · das (5:32)

**On screen:** DAS animation: a jagged but stable coherent-Rayleigh trace; a short stretch of fiber is shaken and its part of the trace flickers; the difference between consecutive traces is flat except one spike; differences stack into a waterfall (distance across, time down) with strike marks at one spot.

**Narration:** DAS uses a laser with a very narrow linewidth, such as a DFB laser from Chapters 6 and 7. Its light is coherent. So inside each short stretch of fiber, the echoes from thousands of scatterers add up with their phases, like ripples on water. The trace becomes a jagged but stable pattern: a fingerprint of that piece of fiber. When a digger shakes the ground, the fiber there is stretched and squeezed by tiny amounts. Our calculation: stretching it by only about 0.5 µm shifts the round-trip phase by a full cycle. The phases change, the interference changes, and the echo from that spot changes. The rest of the fiber stays the same. The interrogator fires pulse after pulse and compares each new trace with the one before. The unchanged parts cancel, and the shaking spot stands out, at its distance. Stack these differences over time and you get a waterfall: distance across, time down. Every bucket strike is a bright mark at one place. How often we can fire pulses, and so which sounds we can hear, is the course check on slide 5.

## Scene 10 · raman (6:47)

**On screen:** Spectrum animation: the 1550 nm laser line, then the Stokes band (~1660 nm) and anti-Stokes band (~1450 nm) grow out of it, each labelled with what the photon does (gives / takes energy); a thermometer slider raises the temperature and the anti-Stokes peak grows while Stokes barely moves; the ratio gives T.

**Narration:** Now heat. Besides Rayleigh, the glass also scatters a little light at new wavelengths. That is Raman scattering: the light exchanges energy with the vibrations of the silica molecules. If the photon gives energy to the glass, it comes back at a longer wavelength: the Stokes band, near 1660 nm for a 1550 nm laser. If it takes energy from a molecule that is already vibrating, it comes back at a shorter wavelength: the anti-Stokes band, near 1450 nm. Hotter glass has more molecules already vibrating, so the anti-Stokes band grows strongly with temperature, while the Stokes band barely changes. The ratio of the two gives the temperature at each point, located with the same z = c·t / 2n. That is distributed temperature sensing: DTS. Raman echoes are much weaker than Rayleigh, so DTS averages thousands of pulses and updates slowly. That is fine, because temperature changes slowly. And it is the same Raman effect that Chapter 10 uses in Raman amplifiers.

## Scene 11 · brillouin (7:59)

**On screen:** Zoom into the laser line: two small Brillouin peaks only ≈ 11 GHz (≈ 0.09 nm) away; the peaks then slide outward as strain changes. Note: “slide spectrum not to scale”.

**Narration:** Brillouin scattering is the third member of the family. Here the light scatters off sound waves travelling in the glass itself. It is shifted by only about eleven gigahertz, less than a tenth of a nanometre, so it sits right beside the laser line. The slide is not to scale there. That shift moves with strain and temperature, so Brillouin sensors measure strain along a fiber. TTRA does not rely on it, so we only mention it.

## Scene 12 · ttra (8:30)

**On screen:** Two columns tied to the case study: Intrusion → large low-frequency vibration → Rayleigh DAS; Leak → high-frequency signal + temperature change → DTGS in the DAS unit. Tag: REAL · CITED.

**Narration:** How does this map onto TTRA? Intrusion is detected from large, low-frequency vibrations in the ground. That is the Rayleigh, DAS part. Leaks are classified from high-frequency signals combined with a temperature change. In the case study, that temperature change is measured by the DAS unit itself, with what AP Sensing calls Distributed Temperature Gradient Sensing (DTGS). So the Raman band on the slide is the textbook way to measure temperature, while TTRA reads the temperature change from the same DAS instrument.

## Scene 13 · summary (9:06)

**On screen:** The real slide 3 returns; the camera zooms onto each of the three bottom cards in turn (green outline), then pulls back to the full slide.

**Narration:** To sum up slide 3 in three cards. Where is it? z = c·t / 2n. An echo at 250 µs comes from 25.5 km. How sharp? Δz = c·τ / 2n. A 100 ns pulse gives about 10.2 m. What changes? Rayleigh responds to sound, Raman to heat. The loss mechanism from Chapter 3 is the signal.

**9:37 · Outro** — KFUPM logo (2 s).
