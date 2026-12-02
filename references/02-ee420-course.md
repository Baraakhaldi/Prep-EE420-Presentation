# EE 420 Optical Fiber Communications: course reference

**Purpose.** This file teaches a Claude session the whole KFUPM EE 420 course (Term 261, textbook J. M. Senior, *Optical Fiber Communications: Principles and Practice*, 3rd ed.). Use it to make a student's term-project presentation look clearly "from the course": use the course's symbols, its formulas, its typical numbers, and its chapter names.

**How to use it.**
- Section 1 gives the course map and grading. Sections 2 to 13 cover one chapter each: ideas, formulas (symbols, units, when to use), typical values, one worked example, and exam traps.
- Section 14 maps the blocks of real systems (sensing and communications) to chapters and formulas. Start there when planning slides.
- Section 15 is the one-page formula quick sheet. Section 16 lists typical values. Section 17 says where each part comes from and what is missing.
- **Labels.** *[slides]* means it is in the instructor's decks. *[sheet]* means it is on an official exam formula sheet. *[Senior]* or *typical value* means standard textbook material that the slides do not state. Say so on a slide if you use it.
- Everything here is written in our own words. Do not copy instructor slides or figures into a student deck. Redraw diagrams and recompute numbers.

---

## 1. Course map

### 1.1 Course identity

| Item | Value |
|---|---|
| Course | EE 420 Optical Fiber Communications, Department of Electrical Engineering, KFUPM |
| Term | 261 (Fall 2026, 19 Aug to about 10 Dec 2026) |
| Textbook | J. M. Senior, *Optical Fiber Communications: Principles and Practice*, 3rd ed. (slide examples are numbered as in Senior, e.g. Example 3.8, 6.3, 8.1) |
| Extra references | G. P. Agrawal, *Fiber-Optic Communication Systems*; J. C. Palais, *Fiber Optic Communications* |
| Slide credits | Some laser and photon figures come from Saleh and Teich, *Fundamentals of Photonics* |

Official course description topics: introduction and advantages of optical fiber communication; optics review; numerical aperture and acceptance angle; the fiber as a waveguide; single-mode and multimode fibers; losses; cables and connections; manufacturing; LEDs; lasers; photodetectors; optical devices (amplifiers, filters, switches, multiplexers, demultiplexers); optical power budgeting; advanced topics.

### 1.2 Week plan (syllabus) and the deck that covers it

| Week | Dates (2026) | Syllabus topic | Deck / chapter (Senior chapter) |
|---|---|---|---|
| 1 | 19 Aug | Introduction | Ray Optics deck, opening slides (Ch 1) |
| 2 | 23–27 Aug | Optical communication, advantages of fiber | Ray Optics deck (Ch 1) |
| 3 | 30 Aug–3 Sep | Optics review: ray optics, NA, acceptance angle, lenses | "Chapter 2 Ray Optics" + "Practice on Ray Optics" (Ch 2) |
| 4 | 6–10 Sep | Fiber waveguides: wave optics, diffraction, SMF vs MMF | "Chapter 2 Wave Optics" (Ch 2) |
| 5 | 13–17 Sep | Transmission: SMF/MMF, dispersion | "Chapter 3 Dispersion" (Ch 3) |
| 6 | 20–22 Sep | Transmission: losses, attenuation, scattering | "Chapter 3 Transmission" (attenuation, scattering, bending) (Ch 3) |
| 7 | 27 Sep–1 Oct | Cables and connections | "Chapter 4 and 5" (joints) (Ch 4–5) |
| 8 | 4–8 Oct | Manufacturing methods | "Chapter 4 and 5" (manufacturing) (Ch 4) |
| 9–10 | 11–19 Oct | LEDs | "Chapter 6 Part 1 Semiconductors", "Chapter 6 and 7 Part 2 LEDs" (Ch 6–7) |
| 11–12 | 25 Oct–5 Nov | Lasers | "Chapter 6 and 7 Part 3 Lasers" (Ch 6) |
| 13 | 8–12 Nov | Photodetectors | "Chapter 8 Photodetectors" (Ch 8) |
| 14–15 | 15–26 Nov | Optical devices | "Chapter 10 Optical Amplifiers" (Ch 10; filters/switches/mux in Ch 5, 10) |
| 16–17 | 29 Nov–10 Dec | Optical power budgeting | No deck found yet; use the Senior method in Section 13 (Ch 12) |

Breaks: National Day 23–24 Sep; midterm break 20–22 Oct; autumn break 22–23 Nov.

Note on order: dispersion is taught in the same Chapter 3 block as attenuation.

### 1.3 Grading

| Component | Weight |
|---|---|
| Quizzes | 12% |
| Homework assignments | 5% |
| Attendance and participation | 3% |
| **Term project** | **15%** |
| Major Exam 1 | 15% |
| Major Exam 2 | 15% |
| Final exam | 35% |

Exams come with an official formula sheet; Section 15 marks the formulas that are on it.

### 1.4 Notation used in the course (keep it on slides)

| Symbol | Meaning | Unit |
|---|---|---|
| c₀ (or c) | speed of light in vacuum ≈ 3×10⁸ | m/s |
| λ₀, λ | vacuum wavelength; wavelength in a medium λ = λ₀/n | m, µm, nm |
| f, ν | optical frequency (unchanged in a medium) | Hz |
| n₁, n₂ | core index, cladding index (n₁ > n₂) | — |
| n₀ | index of the outside medium (air = 1) | — |
| Δ | relative index difference (n₁ − n₂)/n₁ | — (often %) |
| θc, θa | critical angle (from the normal); acceptance half-angle (from the axis) | ° |
| NA | numerical aperture | — |
| a | core **radius** | m |
| V | normalized frequency | — |
| p | graded-index profile parameter (2 = parabolic, ∞ = step) | — |
| α_dB | fiber loss parameter | dB/km |
| τ, σ | pulse broadening (full), rms pulse broadening | s |
| M | material dispersion parameter | ps/(nm·km) |
| B_T, B | bit rate; bandwidth | bit/s; Hz |
| E_g | bandgap energy | eV |
| η_int, η_ext, EQE | internal, external, total quantum efficiency | — |
| τ_r, τ_nr, τ_t | radiative, nonradiative, total carrier lifetime | s |
| g, g_th, α | gain coefficient, threshold gain, loss coefficient | cm⁻¹ or m⁻¹ |
| η, R | detector quantum efficiency, responsivity | —, A/W |
| I_p, I_D, I_L | photocurrent, dark current, surface-leakage current | A |
| G, PCE | amplifier gain, power conversion efficiency | — or dB |

Constants on the Exam 2 sheet: h = 6.6261×10⁻³⁴ J·s, c₀ ≈ 3×10⁸ m/s, e = 1.6×10⁻¹⁹ C. Also k_B = 1.38×10⁻²³ J/K (detector deck), ε₀ = 8.8542×10⁻¹² F/m.

### 1.5 The big picture the course teaches

A fiber link is the classic communication chain: information source → transmitter (electrical drive + **optical source**: LED or laser, E→O) → **fiber cable** (attenuation, dispersion, joints) → optional **optical amplifier** → receiver (**photodetector**, O→E, then amplifier and decision) → destination. Every chapter is one block of this chain, and power budgeting at the end checks that the chain closes.

Advantages of fiber listed in the course: huge potential bandwidth; small size and weight; electrical isolation; immunity to interference and crosstalk; signal security; low loss; ruggedness and flexibility; reliability and easy maintenance; potential low cost.

Telecom bands (ITU names used on the slides): O 1260–1360 nm, E 1360–1460 nm, S 1460–1530 nm, **C 1530–1565 nm (EDFA band)**, L 1565–1625 nm, U 1625–1675 nm.

Theories of optics, in historical order: ray → wave → electromagnetic → quantum. Use the simplest one that explains the effect. Ray optics is the limit of wave optics as λ → 0.

---

## 2. Ray optics (Ch 2 Part 1)

### 2.1 Key ideas
- A medium is described by its refractive index n; light moves at c₀/n inside it.
- **Reflection:** angle of reflection = angle of incidence, both measured from the normal. Rotating a mirror by Δθ turns the reflected ray by 2Δθ. Two mirrors at 90° (corner reflector) always send the ray back at 180°.
- **Refraction:** Snell's law. Going into a denser medium bends the ray toward the normal.
- **Total internal reflection (TIR):** from high index to low index, if the angle from the normal exceeds θc, all the power is reflected. This is what guides light in a fiber.
- **Fiber structure:** core (n₁) inside cladding (n₂ < n₁); the coating, buffer and jacket only protect.
- **Acceptance angle and NA:** only rays inside a cone of half-angle θa at the fiber input are guided. NA is a property of the fiber, not of the outside medium.
- **Meridional rays** pass through the axis; **skew rays** follow a helix and are accepted at larger angles.
- **Multimode step-index fiber** spreads pulses because steep rays travel longer paths (intermodal or modal dispersion). Larger NA gives more spread, so a lower bit rate.
- **Graded-index (GRIN) fiber:** index highest on the axis and falling outward, so the longer outer paths are faster and the arrival times nearly equalise.
- **Thin lenses:** used to couple sources to fibers and fiber to fiber. Ray tracing uses three rays (through the centre, parallel then through F, through F then parallel).

### 2.2 Formulas

| Formula | Symbols and units | Use when |
|---|---|---|
| c₀ = λ₀ f ≈ 3×10⁸ m/s *[sheet]* | λ₀ (m), f (Hz) | converting wavelength and frequency (1 µm ↔ 300 THz) |
| c = c₀/n, λ = λ₀/n, f unchanged *[sheet]* | n (—) | light enters glass |
| θr = θi *[sheet]* | angles from the normal (°) | mirrors; angle with the surface = 90° − θ |
| n₁ sin θ₁ = n₂ sin θ₂ *[sheet]* | angles from the normal | any boundary |
| θc = sin⁻¹(n₂/n₁), n₁ > n₂ *[sheet]* | ° | TIR check: TIR if angle from normal > θc |
| NA = n₀ sin θa *[sheet]* | n₀ outside index (air 1) | NA ↔ acceptance angle |
| NA = √(n₁² − n₂²) *[sheet]* | — | NA from indices |
| NA = n₁ cos θc (memorize) | — | given n₁ and θc |
| Δ = (n₁ − n₂)/n₁ *[sheet]*; n₂/n₁ = 1 − Δ = sin θc | — | Δ given in % |
| NA ≈ n₁√(2Δ) (memorize) | valid for Δ ≪ 1 | weakly guiding fibers |
| Δt = t_max − t_min = (n₁L/(n₂c))(n₁ − n₂) ≈ n₁LΔ/c (memorize; Δt ≈ n₁LΔ/c is on the Exam 2 sheet) | L (m), c (m/s) → s | intermodal delay, step-index MMF |
| B_T,max = 1/(2Δt) (memorize) | bit/s | no overlap of pulses |
| n(r)² = n₁²[1 − 2Δ(r/a)ᵖ] for r ≤ a (memorize) | p profile parameter | describing GRIN cores |
| Δt_GI ≈ n₁Δ²L/(8c) for p ≈ 2 *[Senior; not on slides]* | s | why GRIN is about Δ/8 times better |
| 1/s_o + 1/s_i = 1/f *[sheet]* | distances (any unit) | thin lens |
| \|M_T\| = y_i/y_o = s_i/s_o = θ_o/θ_i *[sheet]* | — | image size; cone angles scale by 1/\|M_T\| |
| \|M_T\| = 1/(s_o/f − 1) (memorize) | — | placing a lens for a given magnification |
| tan θ_o = x/s_o (memorize) | x beam half-width at lens | lens size for a diverging cone |
| R = f tan θa ≈ f·NA (memorize) | R beam radius | lens focusing a collimated beam into a fiber |

### 2.3 Typical values
- Indices *[slides]*: air ≈ 1, water ≈ 1.33, silica ≈ 1.458 (cores 1.45–1.48), Si ≈ 3.48, GaAs ≈ 3.6 (deck lists ≈ 3.66), InP ≈ 3.17.
- Telecom SMF: n₁ = 1.450, n₂ = 1.444 → NA ≈ 0.13, θa ≈ 7.6° (slide example).
- Plastic optical fiber (PMMA core 1.492, cladding 1.402) → NA ≈ 0.51, θa ≈ 30.7° (slide example). Large NA is easy to couple into but has large modal dispersion.
- Modern silica loss ≈ 0.2 dB/km at 1550 nm, which is about 4.5% loss per km *[slides]*.

### 2.4 Worked example (slide-style)
Step-index MMF, n₁ = 1.48, n₂ = 1.46, L = 1 km.
- θc = sin⁻¹(1.46/1.48) = 80.6°. NA = √(1.48² − 1.46²) = 0.243, θa = 14.0° (full cone 28°). Δ = 0.0135.
- Δt = (1.48 × 1000)/(1.46 × 3×10⁸) × (1.48 − 1.46) = 67.6 ns per km.
- B_T,max = 1/(2Δt) = 7.4 Mbit/s. A parabolic GRIN fiber with the same Δ gives Δt ≈ n₁Δ²L/(8c) ≈ 0.11 ns, about 600 times less.

### 2.5 Exam traps
- Angle "with the surface" must be converted to the angle from the normal (90° − angle).
- θc is measured from the normal; θa is measured from the fiber axis.
- "Full cone 10°" means a 5° half-angle.
- NA does not change if the fiber is in water; only θa changes (n₀ sin θa = NA).
- Splices every km on a 10 km link = 9 splices.
- A slab with parallel faces in air returns the ray at its entry angle (only shifted sideways).

---

## 3. Wave optics and fiber modes (Ch 2 Part 2)

### 3.1 Key ideas
- Ray optics fails for (1) focused spot size, (2) beam spreading (diffraction), (3) single-mode fibers whose core is close to λ, and (4) modes.
- **Diffraction limit:** a lens cannot focus a plane wave to a point; the smallest (Airy) spot has radius 1.22λf/D.
- **Gaussian beams:** laser beams keep a Gaussian profile. They have a waist W₀, a Rayleigh range z₀ where the radius grows to √2·W₀ and the on-axis intensity halves, and a far-field divergence θ₀.
- **Guided modes:** only rays whose round-trip phase adds to a multiple of 2π form standing patterns across the core (modes). From Maxwell's equations each field component obeys the wave equation; in a cylindrical fiber the core field follows Bessel J functions and the cladding field decays as modified Bessel K functions.
- Mode families: TE (E_z = 0), TM (H_z = 0), hybrid HE and EH (from skew rays). Because n₁ − n₂ is small (weak guidance), the analysis simplifies (LP modes in Senior).
- A mode is guided when n₂k₀ < β < n₁k₀; its effective index n_eff = β/k₀ lies between n₂ and n₁; normalized b = (n_eff − n₂)/(n₁ − n₂) is between 0 and 1.
- **V-number** decides single-mode vs multimode. V < 2.405 (step-index) means only the fundamental mode (HE₁₁ / LP₀₁) propagates. Above the cutoff wavelength λc the fiber is single-mode.
- Mode count for large V: step-index ≈ V²/2; graded-index ≈ (V²/2)·p/(p+2), so parabolic GRIN carries half as many modes.

### 3.2 Formulas

| Formula | Symbols and units | Use when |
|---|---|---|
| k = 2π/λ = n k₀ *[sheet]* | rad/m | wavenumber in a medium |
| ρs = 1.22 λ f / D *[sheet]* | ρs spot radius (m), D lens diameter | focusing a plane wave |
| W(z) = W₀ √(1 + (z/z₀)²) *[sheet]* | m | beam radius at distance z |
| z₀ = πW₀²/λ ⇔ W₀ = √(λz₀/π) *[sheet gives W₀ form]* | m | Rayleigh range |
| depth of focus = 2z₀ (memorize) | m | |
| θ₀ = λ/(πW₀) *[sheet]* | rad | far-field divergence half-angle |
| I(ρ,z) = I₀ (W₀/W(z))² exp(−2ρ²/W(z)²) *[sheet]* | W/m² | intensity profile |
| ρ₁/₂ = W√(ln2/2) ≈ 0.589 W (memorize) | m | half-intensity radius |
| W₀′ = λf/(πW₀) *[sheet]* | m | focused waist of a collimated Gaussian beam |
| ∇²ψ = (1/v_p²) ∂²ψ/∂t², v_p = 1/√(µε) | — | concept only |
| n₂k₀ < β < n₁k₀ | rad/m | guided-mode condition |
| V = (2πa/λ) NA = k a √(n₁² − n₂²) *[sheet]* | a = core radius | mode regime |
| V < 2.405 (step-index single-mode) | — | single-mode test |
| λc = 2πa·NA/2.405 *[sheet]* | m | single-mode for λ > λc |
| V < 2.405 √(1 + 2/p) (graded-index single-mode) | p = 2 gives 3.40 | |
| M_s ≈ V²/2 *[sheet]* | modes | step-index, large V |
| M_g ≈ (V²/2)·p/(p + 2) *[sheet]* | modes | graded-index, large V |
| MFD = 2w, w/a ≈ 0.65 + 1.619V^(−3/2) + 2.879V^(−6) *[Senior / Marcuse; not on slides]* | m; valid about 1.2 < V < 2.4 | mode-field diameter of SMF |

**Mode-field diameter (MFD).** Not in the slides. Standard idea: in a single-mode fiber the fundamental mode is close to a Gaussian whose 1/e² intensity diameter is the MFD. It is larger than the core because part of the field travels in the cladding. Typical value: standard SMF (G.652) MFD ≈ 9.2 µm at 1310 nm and ≈ 10.4 µm at 1550 nm with an 8.2–9 µm core (typical values). MFD sets splice loss and bend sensitivity.

### 3.3 Typical values
- SMF core diameter 8–10 µm, cladding 125 µm; MMF cores 50 or 62.5 µm (typical values).
- Example (Assignment 2): a = 4.20 µm, 1.450/1.444 → NA = 0.132; V = 2.65 at 1.31 µm (multimode), V = 2.24 at 1.55 µm (single-mode); λc = 1.446 µm.
- Slide example: a = 25 µm, 1.48/1.46, λ = 1.3 µm → V = 29.3, about 429 modes.

### 3.4 Worked example
He-Ne beam, λ = 633 nm, spot size 2W₀ = 0.1 mm (slide example).
- W₀ = 0.05 mm. θ₀ = 633×10⁻⁹/(π × 0.05×10⁻³) = 4.0 mrad = 0.23°.
- z₀ = πW₀²/λ = 12.4 mm, depth of focus 24.8 mm.
- At z = 1 m ≫ z₀: W ≈ θ₀z ≈ 4 mm; at 1 km about 4 m. A laser beam spreads, which is why we put light in a fiber.

Single-mode design: a_max = 2.405λ/(2π·NA). The slide example (1.450/1.446, NA = 0.108, λ = 1550 nm) gives a_max ≈ 5.51 µm; with 1.450/1.444 (NA = 0.132) it drops to ≈ 4.5 µm. Design over a band must be checked at the **shortest** λ.

### 3.5 Exam traps
- "Spot size 2W₀" and "core diameter" are diameters: halve them first.
- V uses the core **radius** a.
- Mode-count formulas only work for large V.
- θ₀ comes out in radians.
- Single-mode for λ **above** λc.

---

## 4. Attenuation (Ch 3 Part 1)

### 4.1 Key ideas
- Power decays exponentially with distance, so a constant fraction is lost per km. In dB, multiplicative losses become sums.
- History *[slides]*: before 1970, loss was dominated by transition-metal impurities (Fe, Cu, Mn ...). 1970: first fiber below 20 dB/km. Today: silica below 0.2 dB/km.
- Mechanisms (course classification):
  - **Absorption.** *Intrinsic*: UV absorption (electron transitions, short λ) and IR absorption (molecular vibrations, beyond about 1.6 µm). *Extrinsic*: transition-metal ions, and water as OH⁻ (main peak near 1.38–1.39 µm).
  - **Scattering.** *Rayleigh*: inhomogeneities much smaller than λ; loss ∝ 1/λ⁴; the dominant intrinsic loss; scatters in all directions, including backward (this backward part is the basis of OTDR and distributed sensing). *Mie*: inhomogeneities comparable to λ, mainly forward; reduced by better manufacturing, controlled extrusion/coating, larger Δ. *Nonlinear scattering* (stimulated Brillouin and Raman) at high power (*[Senior]*).
  - **Bending loss.** At a bend the outer part of the mode would have to travel faster than light in the cladding; it cannot, so it radiates. Loss rises sharply when the bend radius is below a critical radius Rc. **Microbending** (small random bends from cabling or pressure) is the same physics at small scale *[Senior; not detailed on slides]*.
- The minimum loss near 1550 nm happens because Rayleigh scattering falls with λ while IR absorption rises.

### 4.2 Formulas

| Formula | Symbols and units | Use when |
|---|---|---|
| α_dB L = 10 log₁₀(P_i/P_o) *[sheet]* | α_dB (dB/km), L (km) | fiber loss |
| Loss (dB) = 10 log₁₀(P_i/P_o) ⇔ P_i/P_o = 10^(Loss/10) *[sheet gives first]* | dB | any element |
| G_tot = G₁ + G₂ + G₃ (memorize) | dB (loss negative) | cascaded elements |
| P_dBm = 10 log₁₀(P/1 mW), P_dBµ = 10 log₁₀(P/1 µW) *[sheet]* | dBm, dBµ = dBm + 30 | absolute levels |
| P_o,dBm = P_i,dBm − Loss_dB; P(L)_dBm = P(0)_dBm − α_dB L (memorize) | | power along a link |
| Rayleigh loss ∝ 1/λ⁴ (memorize) | | compare wavelengths |
| Rc ≈ 3n₁²λ / [4π(n₁² − n₂²)^(3/2)] (memorize) | m | critical bend radius, multimode |

Handy levels: 0.1 mW = −10 dBm, 1 mW = 0 dBm, 2 mW ≈ 3 dBm, 10 mW = 10 dBm, 1 W = 30 dBm. 3 dB ≈ ×2, 10 dB = ×10, 20 dB = ×100.

### 4.3 Typical values
- Standard SMF: ≈ 0.35 dB/km at 1310 nm, ≈ 0.2 dB/km at 1550 nm (typical; the slides give "< 0.2 dB/km"); MMF at 850 nm ≈ 2.5–3 dB/km (typical).
- Rayleigh scattering at 850 nm is (1550/850)⁴ ≈ 11 times stronger than at 1550 nm; at 1310 nm about 2 times stronger.
- Rc for an MMF (n₁ = 1.5, Δ = 1%, λ = 0.82 µm) ≈ 47 µm; for a weakly guiding SMF-like fiber (1.46/1.457, 1.55 µm) about 1 mm. Real SMF bend loss becomes noticeable at radii of a few cm and below (typical); bend-insensitive fiber (G.657) tolerates 7.5–15 mm (typical).

### 4.4 Worked example (Senior Example 3.1, used on the slides)
120 µW launched into 8 km; 3 µW out.
- Loss = 10 log₁₀(120/3) = 16.0 dB; α_dB = 2.0 dB/km.
- A 10 km link of the same fiber with a 1 dB splice every km: 20 dB + 9 dB = 29 dB; P_i/P_o = 10^2.9 ≈ 794.
- In dBm form: an LED of 2 mW = 3 dBm through 23 dB of loss gives −20 dBm = 10 µW (slide example).

### 4.5 Exam traps
- dB is a ratio; dBm is a level. Subtract dB from dBm; never add two dBm values.
- 10 dBm is 10 mW, not 10 W.
- Count splices correctly (N − 1 inside a link of N sections).

---

## 5. Dispersion (Ch 3 Part 2)

### 5.1 Key ideas
- Dispersion spreads pulses in time. Spread pulses overlap (inter-symbol interference, ISI), which limits the bit rate.
- Types on the slides: **intermodal** (multimode only); **chromatic (intramodal)** = **material** (n depends on λ) + **waveguide** (guidance depends on λ); **profile** dispersion is also listed. Polarization-mode dispersion and nonlinear effects are named in the chapter outline but not computed.
- Sources emit a spread of wavelengths: LEDs tens of nm; laser diodes a few nm down to pm. Material broadening is proportional to source width, so lasers help.
- **Phase velocity** v_p = c/n; **group velocity** v_g = dω/dβ = c/N_g with group index N_g = n₁ − λ dn₁/dλ. Pulses (energy) travel at v_g.
- In a step-index MMF, intermodal dispersion dominates, so a better source barely helps. A laser helps a lot only in single-mode fiber.
- Single-mode fiber has no intermodal dispersion.
- Bandwidth–length product B×L is roughly constant for a given fiber: doubling L halves B.

### 5.2 Formulas

| Formula | Symbols and units | Use when |
|---|---|---|
| B_T ≤ 1/(2τ) *[sheet]* | τ full broadening (s) | no-overlap bit rate |
| RZ: B_T,max = B; NRZ: B_T,max = 2B *[sheet]* | B bandwidth (Hz) | bit rate ↔ bandwidth |
| B_T(max) ≈ 0.2/σ (memorize) | σ rms broadening (s) | better estimate from rms |
| τ/L (ns/km), B×L (MHz·km) (memorize) | | per-length figures |
| N_g = n₁ − λ dn₁/dλ, v_g = c/N_g *[sheet]* | — | group index |
| τ_m = L N_g / c *[sheet]* | s | material pulse delay |
| M = (λ/c)\|d²n₁/dλ²\| = (1/(cλ))\|λ² d²n₁/dλ²\| *[sheet, first form]* | s/(nm·km) with c in km/s and λ in nm | material dispersion parameter |
| σ_m = σ_λ L M *[sheet]* | σ_λ (nm), L (km), M (ps/(nm·km)) → ps | material rms broadening |
| σ_λ = (σ_λ/λ)·λ | nm | given relative width |
| δT_s ≈ n₁LΔ/c *[sheet as Δt]* | s | intermodal delay difference |
| σ_s ≈ L n₁ Δ/(2√3 c) *[sheet]* ≈ L·NA²/(4√3 n₁ c) (memorize NA form) | s | intermodal rms broadening, step-index |
| σ_T = √(σ_m² + σ_s²) *[sheet]* | s | total rms in MMF |
| Δτ_chrom = \|D\| L Δλ, D = M + waveguide term *[Senior]* | D in ps/(nm·km) | SMF chromatic spread |

### 5.3 Typical values
- Best bandwidth–length products *[slides]*: step-index MMF ≈ 20 MHz·km; graded-index MMF ≈ 1 GHz·km; single-mode ≈ 100 GHz·km.
- Standard SMF chromatic dispersion D ≈ 17 ps/(nm·km) at 1550 nm, zero near 1310 nm (typical; G.652). Dispersion-shifted fiber moves the zero to 1550 nm.
- Material M near 850 nm ≈ 80–100 ps/(nm·km) (course examples).

### 5.4 Worked example (Senior Ex 3.10, used on the slides)
Step-index MMF, NA = 0.3, n₁ = 1.45, M = 250 ps/(nm·km), LED σ_λ = 50 nm, per km.
- σ_m = 50 × 1 × 250 ps = 12.5 ns/km.
- σ_s = (1000 × 0.09)/(4√3 × 1.45 × 2.998×10⁸) = 29.9 ns/km.
- σ_T = √(12.5² + 29.9²) = 32.4 ns/km → B×L = 0.2/σ_T = 6.2 MHz·km.

SMF version (typical values): 40 km of SMF at 1550 nm, D = 17 ps/(nm·km), source width 0.1 nm → Δτ ≈ 68 ps, fine for 2.5 Gb/s but marginal near 10 Gb/s without compensation.

### 5.5 Exam traps
- 1/(2τ) uses full τ; 0.2/σ uses rms σ. Do not mix.
- Add material and intermodal in quadrature, never directly.
- Relative spectral width: multiply by λ first.
- In M, use c = 2.998×10⁵ km/s and λ in nm to get s/(nm·km); in SI it is s/m².
- dn/dλ is negative in the normal region, so N_g > n and v_g < v_p.
- NA² = 0.09 for NA = 0.3.

---

## 6. Fiber joints and manufacturing (Ch 4–5)

### 6.1 Key ideas
- **Joints:** permanent **splices** (fusion or mechanical) and demountable **connectors**. Every joint loses some power.
- **Intrinsic joint losses** (due to the fibers): Fresnel reflection at any index step; different core or cladding diameters; different NA or Δ; different index profiles; fiber faults (core ellipticity, core-cladding concentricity). Best results come from identical fibers made to tight tolerances.
- **Extrinsic (misalignment) losses:** **lateral** offset (worst), **longitudinal** gap, **angular** tilt. The course shows these as a figure; the formulas below are *[Senior]*.
- **Fresnel reflection:** at an air gap there are two interfaces (glass→air and air→glass). Index-matching gel (n ≈ n_core) removes it.
- **Fusion splicing:** fibers are cleaved (score and bend for smooth, square ends), aligned, and an electric arc melts them together; the splicer estimates loss and tests strength.
- **Mechanical splicing:** tubes or V-grooves hold the ends; transparent adhesive (epoxy) seals and index-matches.
- **Manufacturing** *[deck has a heading only; standard Senior content]*: make a high-purity glass **preform** by vapour-phase deposition (MCVD, inside a silica tube; OVD, outside a rod; VAD, axial), with dopants (GeO₂ raises n in the core; F or B₂O₃ lowers it) that set the index profile; then **draw** the fiber in a draw tower by heating the preform tip to about 2000 °C and pulling it to 125 µm diameter, with online diameter control and a UV-cured polymer coating. Vapour-phase methods remove transition metals and water, which is how losses fell below 1 dB/km.

### 6.2 Formulas

| Formula | Symbols and units | Use when |
|---|---|---|
| η = P_out/P_in; IL = 10 log₁₀(P_in/P_out) *[slides]* | —, dB | coupling efficiency, insertion loss |
| r = ((n₁ − n₂)/(n₁ + n₂))² *[sheet]* | — | Fresnel reflection, one interface, normal incidence |
| T = 1 − r = 4n₁n₂/(n₁ + n₂)² *[sheet]* | — | transmission |
| Loss_Fres = −10 log₁₀(1 − r) *[sheet]* | dB per interface | |
| Lateral offset y, SMF: Loss ≈ 4.34 (y/w)² dB *[Senior, Gaussian mode]* | w = MFD/2 | SMF lateral offset |
| Angular tilt θ, SMF: Loss ≈ 4.34 (π n₂ w θ/λ)² dB *[Senior]* | θ rad | SMF tilt |
| MFD mismatch: Loss = −20 log₁₀(2w₁w₂/(w₁² + w₂²)) dB *[Senior]* | | splicing different SMFs |
| Core-size mismatch (MMF, a₂ < a₁, uniform fill): Loss ≈ −10 log₁₀((a₂/a₁)²) dB *[Senior, approximate]* | | |
| NA mismatch (NA₂ < NA₁): Loss ≈ −10 log₁₀((NA₂/NA₁)²) dB *[Senior, approximate]* | | |

### 6.3 Typical values
- Glass–air (n = 1.5): r = 4%, 0.177 dB per interface; an air-gap joint ≈ 0.36 dB.
- Fusion splice ≈ 0.02–0.1 dB; mechanical splice ≈ 0.1–0.5 dB; connector pair ≈ 0.2–0.5 dB (typical values).
- Connector return loss: UPC ≈ 50 dB, APC ≈ 60 dB or more (typical values). Angled (APC) connectors matter in sensing because reflections swamp weak backscatter.

### 6.4 Worked example (slide example)
Air → fiber 1 (2 km, 0.23 dB/km) → air → fiber 2 (1 km, 0.34 dB/km) → air, n = 1.5.
- Four glass–air interfaces × 0.177 dB = 0.7 dB.
- Propagation: 0.46 + 0.34 = 0.8 dB. Total 1.5 dB → P₂/P₁ = 10^(−0.15) = 70.8%.

Backwards: two identical fibers with an air gap lose 0.46 dB in total → (1 − r)² = 10^(−0.046) → r = 0.0516 → √r = (n − 1)/(n + 1) → n = 1.59.

### 6.5 Exam traps
- Air gap = two interfaces. Count the end faces at the input and output too.
- Two fibers in contact with different indices still reflect a little; each interface gets its own r.
- dB losses add; fractions multiply.
- Lateral offset is the most damaging misalignment.

---

## 7. Photons and semiconductors (Ch 6 Part 1)

### 7.1 Key ideas
- Light is made of photons: zero rest mass, energy hν, momentum, spin (polarization). Planck (1900) quantized the cavity walls; Einstein (1905) quantized the light itself.
- Photon detection is probabilistic: a photon is found where the intensity is high.
- **Photon flow:** power → photons per second; energy → photon number; intensity → photon-flux density.
- **What a good fiber source needs** *[slides]*: wavelength in a low-loss window; narrow spectrum (low dispersion); ideally in the low-dispersion window; high power and efficiency; directional emission for fiber coupling; electrical drive; fast modulation; long life; stable power.
- **Bands:** valence band (highest full, top E_v), conduction band (lowest empty, bottom E_c), separated by the bandgap E_g. Semiconductors have bandgaps comparable to optical photon energies, and the gap can be tuned by composition.
- **Doping:** n-type (group V donor, level E_D just below E_c; majority electrons); p-type (group III acceptor, level E_A just above E_v; majority holes).
- **pn junction:** diffusion creates a depletion region with a field and built-in potential. **Reverse bias** widens it (photodiodes). **Forward bias** narrows it; carriers cross and recombine, which emits light (LEDs, lasers).
- **Direct vs indirect gap:** direct (GaAs, InP, InGaAs, InGaAsP) emits efficiently; indirect (Si 1.12 eV, Ge 0.67 eV, GaP) needs a phonon to conserve momentum, so emission is unlikely. Si and Ge still make good **detectors**.

### 7.2 Formulas

| Formula | Symbols and units | Use when |
|---|---|---|
| E = hν = hc/λ *[sheet]* | J | photon energy |
| E(eV) = 1.24/λ(µm) *[sheet]* | eV | quick conversion |
| Φ = P/(hν) *[sheet]* | photons/s | photon flux |
| n̄ = E/(hν) *[sheet]* | photons | photon number from energy |
| φ = I/(hν) *[sheet]* | photons/(s·m²) | photon-flux density |
| n = p = n_i = K exp(−E_g/(2k_BT)) (memorize) | m⁻³ | intrinsic carriers |
| p n = n_i² (memorize) | | mass-action law |

### 7.3 Typical values
- Photon at 1 µm: 1.99×10⁻¹⁹ J = 1.24 eV; at 1550 nm: 0.80 eV = 1.28×10⁻¹⁹ J.
- 1 mW at 1550 nm ≈ 7.8×10¹⁵ photons/s.
- Bandgaps: GaAs 1.43 eV (870 nm), Si 1.12 eV, Ge 0.67 eV, InGaAs (lattice-matched to InP) ≈ 0.75 eV (cutoff ≈ 1.65 µm, typical).

### 7.4 Worked example (instructor practice sheet, Problem 1)
850 nm, 1.50 mW on 0.0400 mm².
- E = hc/λ = 2.34×10⁻¹⁹ J = 1.46 eV.
- Φ = 1.5×10⁻³/2.34×10⁻¹⁹ = 6.41×10¹⁵ photons/s; in 2 µs: 1.28×10¹⁰ photons.
- φ = Φ/A = 6.41×10¹⁵/(4×10⁻⁸ m²) = 1.60×10²³ photons/(s·m²).

### 7.5 Exam traps
- 1 mm² = 10⁻⁶ m².
- Use the sheet's constants (h = 6.6261×10⁻³⁴, e = 1.6×10⁻¹⁹) to match the answer key.

---

## 8. LEDs (Ch 6–7 Part 2)

### 8.1 Key ideas
- **Materials:** elemental Si/Ge are not used for emission. Binary III–V: GaAs was first. Ternary Al_xGa₁₋ₓAs (gap set by x, 0.8–0.9 µm); In_xGa₁₋ₓAs for near-IR sources and detectors. Quaternary In₁₋ₓGaₓAs_yP₁₋y: most freedom, can be lattice-matched to InP and reach 1.3–1.55 µm.
- **Three electron transitions:** absorption, spontaneous emission (random phase, direction, polarization: LEDs), stimulated emission (identical photon: lasers).
- **LED pros:** simple and cheap, reliable, less temperature dependent, simple drive, linear light–current curve. **Cons:** low power into a fiber (µW), low modulation bandwidth, harmonic distortion.
- **Structure:** pn junction with contacts; heterostructures confine carriers for efficiency. Surface-emitting (SLED) or edge-emitting (ELED); ELED has the narrower spectrum (about 75 nm vs 125 nm on the slide figure).
- **Efficiency chain:** current → carriers (i/e per second) → photons generated (η_int) → photons that escape (η_ext, limited by TIR at the chip surface and Fresnel reflection) → EQE = η_int η_ext. Higher temperature lowers η_int and output.
- **Spectrum:** described by FWHM, tens of nm, sometimes over 100 nm.
- **Modulation:** carrier lifetime τ_t limits speed (response e^(−t/τ)). Electrical power ∝ I² ∝ P_o², so the electrical 3-dB point is at P_o ratio 0.707 and the optical one at 0.5: **f_o,3dB = √3 f_e,3dB**.

### 8.2 Formulas

| Formula | Symbols and units | Use when |
|---|---|---|
| E_g = 1.424 + 1.266x + 0.266x² (memorize) | eV, 0 ≤ x ≤ 0.37 | Al_xGa₁₋ₓAs |
| E_g = 1.35 − 0.72y + y², y = 2.2x (memorize) | eV, 0 ≤ x ≤ 0.47 | In₁₋ₓGaₓAs_yP₁₋y (x = Ga fraction, y = As fraction) |
| λ(µm) = 1.24/E_g(eV) | | peak wavelength |
| R_t = R_r + R_nr = i/e (steady state) | s⁻¹ | recombination rates |
| τ_t = N/R_t, τ_r = N/R_r, τ_nr = N/R_nr *[sheet]* | s | lifetimes |
| τ_t = 1/(1/τ_r + 1/τ_nr) = τ_rτ_nr/(τ_r + τ_nr) *[sheet]* | s | total lifetime (like parallel resistors) |
| η_int = R_r/R_t = τ_nr/(τ_r + τ_nr) = τ_t/τ_r *[sheet]* | — | internal QE |
| P_int = η_int (hν/e) i *[sheet]* = η_int E(eV) i | W | internal optical power |
| η_ext1 = (1 − cos θc)/2 ≈ n₂²/(4n₁²) *[sheet]* | — | escape cone |
| η_ext2 = 4n₁n₂/(n₁ + n₂)² *[sheet]* | — | Fresnel transmission |
| η_ext = η_ext1 η_ext2 ≈ 1/[n(n + 1)²] into air | — | external efficiency |
| EQE = η_int η_ext *[sheet]* | — | total efficiency |
| P_o(ω)/P_o,DC = 1/√(1 + (ωτ_t)²) *[sheet]* | ω = 2πf | modulation response |
| f_e,3dB = 1/(2πτ_t); f_o,3dB = √3/(2πτ_t) *[sheet]* | Hz | bandwidths |

### 8.3 Typical values
- LED power coupled into fiber: tens of µW (MMF) (typical); spectral width 30–60 nm at 850 nm and 60–150 nm at 1310 nm (typical; slides: tens of nm, > 100 nm possible).
- η_ext into air for n = 3.5: about 1.4%. GaAs (3.6) against silica (1.48): r = 0.174, 0.83 dB.
- Modulation bandwidth: tens to a few hundred MHz (slide example 31.8 MHz electrical for τ = 5 ns).

### 8.4 Worked example (slide example, 1310 nm InGaAsP LED)
i = 40 mA, τ_r = 30 ns, τ_nr = 100 ns.
- τ_t = 30×100/130 = 23.1 ns; η_int = 23.1/30 = 0.769.
- P_int = 0.769 × (1.24/1.31) eV × 0.040 A = 29.1 mW.
- With n = 3.5 into air, η_ext ≈ 1.4% → about 0.41 mW leaves the chip.
- Bandwidth: f_e,3dB = 1/(2π × 23.1 ns) = 6.9 MHz; f_o,3dB = 11.9 MHz.

### 8.5 Exam traps
- η_int = τ_t/τ_r (radiative), not τ_t/τ_nr.
- In In₀.₇₄Ga₀.₂₆As₀.₅₇P₀.₄₃, x = 0.26 (Ga) and y = 0.57 (As).
- Going from λ back to x needs a quadratic; keep the root in range.
- Current in A, λ in m.
- Optical bandwidth is √3 times the electrical bandwidth.

---

## 9. Lasers (Ch 6–7 Part 3)

### 9.1 Key ideas
- A laser = a **pumped gain medium** + **optical feedback** (two mirrors, one more reflective). Feedback lets one photon stimulate many identical photons, which builds **coherence**.
- **Stimulated emission:** the new photon has the same frequency, phase, direction and polarization. Laser light is spatially and temporally coherent.
- **Population inversion:** absorption and stimulated emission are equally likely per electron, so gain needs more electrons in the conduction band than in the valence band; this is why pumping (current injection) is needed.
- **Semiconductor feedback:** the cleaved facets reflect by Fresnel reflection (r ≈ 0.32 for GaAs/air), so no extra mirror is needed.
- **Fabry–Perot (FP) cavity:** standing waves at λ_m = 2nL/m; modes spaced by the free spectral range (FSR). If many modes fall under the gain curve the laser is multimode (spectral width of a few nm). To get one mode: make the FSR wider than the gain (short cavity) or use a wavelength-selective feedback.
- **DFB** (distributed feedback: periodic index grating along the gain region) and **DBR** (distributed Bragg reflector mirrors outside the gain region) select one wavelength via the Bragg condition λ_B = 2n_eff Λ/m *[Bragg condition from Senior; DFB/DBR named on slides]*.
- **Threshold:** lasing starts when round-trip gain equals round-trip loss. Below threshold the output is weak spontaneous emission (LED-like); above it, power rises steeply with current (stimulated emission region).
- **Rate equations** link carrier density n and photon density φ; at steady state above threshold φ_s = τ_ph (J − J_th)/(ed).
- **Efficiencies:** internal, total (external), differential (slope), and external power efficiency (wall-plug).
- **Stability:** output depends on current and temperature. Feedback from a monitor photodiode on the rear facet stabilises power; a thermoelectric cooler (TEC) fixes the temperature.
- **Pros:** electrical injection, high power, directional, fast, narrow spectrum. **Cons:** fabrication complexity, temperature sensitivity, long-term reliability.

### 9.2 Formulas

| Formula | Symbols and units | Use when |
|---|---|---|
| λ_m = 2nL/m *[slides]* | L cavity length, m integer | FP mode wavelengths |
| Δλ = λ²/(2nL); Δν = c/(2nL) *[slides]* | m; Hz | FSR (mode spacing) |
| r = ((n₁ − n₂)/(n₁ + n₂))² *[slides]* | — | facet reflectivity |
| g_th = α + (1/(2L)) ln(1/(r₁r₂)) *[slides]* | cm⁻¹ | threshold gain |
| dn/dt = J/(ed) − n/τ_sp − Cnφ *[slides]* | m⁻³s⁻¹ | carrier rate equation |
| dφ/dt = Cnφ + δ n/τ_sp − φ/τ_ph *[slides]* | | photon rate equation |
| n_th = 1/(Cτ_ph); φ_s = τ_ph (J − J_th)/(ed) *[slides]* | | threshold and above-threshold photon density |
| g_th = β̄ J_th *[slides]* | β̄ gain factor (cm/A, Senior writes A cm⁻³ units) | threshold current density |
| I_th = J_th × (cavity length × width) | A | threshold current |
| η_int = (P_int/hν)/(I/e) | — | internal efficiency |
| η_T = (P_out/hν)/(I/e) = P_out/(I E_g) | — | total efficiency |
| η_D = (dP/dI)(e/hν) | — | differential efficiency (slope × e/hν) |
| η_ep = P_out/(IV) = η_T (E_g/V) | — | external power (wall-plug) efficiency |
| L_coh ≈ c/(n Δν) *[typical relation, not on slides]* | m | coherence length from linewidth |

### 9.3 Typical values
- FP laser diode spectral width 1–5 nm; DFB linewidth about 1–10 MHz; narrow-linewidth fiber or external-cavity lasers for DAS and coherent links below 1 kHz to a few kHz (typical values). The slides say laser spectra range from a few nm to a few pm.
- FSR for n = 3.6, L = 300 µm at 1550 nm: Δλ ≈ 1.1 nm, Δν ≈ 139 GHz.
- Threshold currents: a few mA to tens of mA for modern buried-heterostructure lasers; uncoated broad-area examples in Senior give hundreds of mA (typical).
- Output power: a few mW (DFB transmitters) to about 100 mW (pump lasers) (typical).

### 9.4 Worked example (slide example)
AlGaAs laser, L = 250 µm, α = 10 cm⁻¹, uncoated facets r = 0.32.
- g_th = 10 + (1/(2 × 0.025 cm)) ln(1/0.32²) = 10 + 20 × 2.28 = 55.6 cm⁻¹.
- With one facet coated to 0.90: g_th = 10 + 20 ln(1/(0.9 × 0.32)) = 34.9 cm⁻¹. Coating lowers the threshold.
- Senior Ex 6.5 continues this: with β̄ = 21×10⁻³ and width 100 µm, J_th = 55.6/0.021 ≈ 2.65×10³ A/cm², I_th = J_th × (0.025 × 0.01 cm²) ≈ 0.66 A.
- Wall-plug (Senior Ex 6.6): η_T = 18%, V = 2.5 V, E_g = 1.43 eV → η_ep = 0.18 × 1.43/2.5 ≈ 10%.

### 9.5 Exam traps
- Use L in cm if α is in cm⁻¹.
- r₁r₂ is a product of the two facet reflectivities (Senior writes (1/L)ln(1/r) when r₁ = r₂ = r; same thing).
- Single-mode laser ≠ single-mode fiber.

---

## 10. Photodetectors (Ch 8)

### 10.1 Key ideas
- A photodetector turns changes in photon flux into changes in current. Requirements: high responsivity, low noise, wide bandwidth, fast response, low temperature sensitivity, small, cheap, long life, matched to fiber size.
- Types: photomultipliers, photoconductors, phototransistors, photodiodes. Fiber systems use **PIN photodiodes** and **avalanche photodiodes (APDs)**.
- **Absorption needs hν > E_g**, so the bandgap sets an upper **cutoff wavelength**. At short λ, absorption is very strong near the surface, where carriers recombine, so responsivity falls there too.
- A reverse-biased junction's field separates electron–hole pairs. Adding an intrinsic (i) layer widens the depletion region, so more light is absorbed where carriers drift fast (p-i-n).
- Carriers made outside the depletion region diffuse slowly; some recombine and some add a slow tail.
- **Speed limits:** drift time across the depletion width w; diffusion time; RC time of junction capacitance with the load. A larger area collects more light but raises capacitance and lowers bandwidth. Rise and fall times are measured 10% to 90%.
- **Noise:** shot (quantum) noise of the photocurrent (Poisson arrivals); dark-current shot noise; surface-leakage shot noise; thermal (Johnson–Nyquist) noise of the load. Independent noises add as mean-square currents. **Receiver sensitivity** = minimum optical power for a required SNR or bit-error rate.
- Materials *[slides figure]*: Si (about 0.4–1.1 µm, peak near 0.9 µm), Ge (to about 1.6–1.8 µm, higher dark current), InGaAs (about 1.0–1.7 µm, best for 1310/1550 nm).
- **APD** *[named on slides; theory from Senior]*: a high field region multiplies each photo-carrier by impact ionization with mean gain M (typically 10–100). Signal grows as M², but noise grows as M²F(M), where the excess noise factor F(M) ≈ kM + (1 − k)(2 − 1/M) with k the ionization-coefficient ratio (≈ 0.02 Si, ≈ 0.4–0.5 InGaAs, typical). An APD wins when thermal noise dominates; there is an optimum M.

### 10.2 Formulas

| Formula | Symbols and units | Use when |
|---|---|---|
| I_p = (P_o/hν)(1 − r)(1 − e^(−α_abs w)) e *[slides]* | w absorption width; r surface reflection | photocurrent from physics |
| λ_c(µm) = 1.24/E_g(eV) *[slides]* | µm | cutoff wavelength |
| η = (I_p/e)/(P_o/hν) = electrons collected / incident photons *[slides]* | — | quantum efficiency |
| R = I_p/P_o = ηe/(hν) = ηeλ/(hc) ≈ ηλ(µm)/1.24 *[slides]* | A/W | responsivity |
| t_drift = w/v_d; B_m = v_d/(2πw) *[slides]* | s; Hz | transit-time bandwidth |
| C_j = ε₀ε_r A/w *[slides]* | F | junction capacitance |
| B_RC = 1/(2πR_L C_j) *[Senior]* | Hz | RC bandwidth |
| t_r ≈ 0.35/B *[Senior]* | s | rise time ↔ 3-dB bandwidth (single pole) |
| ⟨i_shot²⟩ = 2eI_pB *[slides]* | A² | shot noise |
| ⟨i_D²⟩ = 2eI_DB; ⟨i_L²⟩ = 2eI_LB *[slides]* | A² | dark and leakage noise |
| ⟨i_T²⟩ = 4k_BTB/R_L *[slides]* | A² | thermal noise |
| SNR = I_p² / [2e(I_p + I_D + I_L)B + 4k_BTB/R_L] *[slides]* | — | PIN receiver SNR |
| SNR_APD = (M I_p)² / [2e(I_p + I_D)B M² F(M) + 4k_BTB/R_L] *[Senior]* | — | APD receiver SNR |

### 10.3 Typical values
- Responsivity: InGaAs PIN ≈ 0.9–1.0 A/W at 1550 nm (η = 0.8 gives 1.0 A/W; η = 0.9 gives 1.12 A/W); Si ≈ 0.4–0.6 A/W at 850 nm (typical; slide figure shows Si peaking near 0.6 A/W, InGaAs near 1 A/W).
- Ideal responsivity grows linearly with λ up to λc (0.88 A/W at 1.1 µm for η = 1, slide figure).
- Dark current: InGaAs PIN ≈ 1–10 nA (slide example 4 nA); Ge much higher (typical).
- Receiver sensitivity at 10 Gb/s: PIN ≈ −18 to −20 dBm, APD ≈ −25 to −28 dBm (typical values).

### 10.4 Worked example (slide example)
InGaAs PIN at 1300 nm: η = 0.9, I_D = 4 nA, R_L = 1 kΩ, T = 293 K, P_o = 300 nW, B = 20 MHz.
- R = ηeλ/(hc) = 0.94 A/W → I_p = 0.283 µA.
- i_shot,rms = √(2eI_pB) = 1.34 nA; i_D,rms = 0.16 nA; i_T,rms = √(4k_BTB/R_L) = 18.0 nA → thermal noise dominates.
- SNR = I_p²/(sum of mean squares) ≈ 245 = 23.9 dB.
- *[Senior-style extension]* An InGaAs APD with M = 10 and F ≈ 5 under the same conditions gives about 38 dB, because the thermal term is no longer dominant.

Speed (Senior Ex 8.5): Si p-i-n with w = 25 µm and v_d = 3×10⁴ m/s → B_m = v_d/(2πw) = 191 MHz, response time ≈ 5.2 ns (ignoring diffusion and RC).

### 10.5 Exam traps
- Responsivity uses λ in m (or the 1.24 shortcut with µm).
- Add noise **powers** (mean squares), not rms currents.
- Bandwidth B in the noise formulas is the receiver bandwidth.
- Above λc there is no response at all.

---

## 11. Optical amplifiers (Ch 10)

### 11.1 Key ideas
- Long links need repeaters. Electronic regenerators (demux → O/E → amplify → retime → reshape → E/O → mux) are needed per wavelength, which is very inefficient for WDM. **One optical amplifier amplifies all wavelengths at once** and is transparent to format and bit rate.
- Placement: **booster (power)** amplifier after the transmitter, **in-line** amplifier along the link, **preamplifier** before the receiver.
- An optical amplifier is basically a laser without feedback: stimulated emission in a pumped (optically or electrically) medium with population inversion. Gain depends on wavelength, signal intensity and medium.
- **SOA (semiconductor optical amplifier):** electrically pumped; small; facet reflections must be suppressed (anti-reflection coatings, angled or tilted facets) or it becomes a laser. Broad gain (about 1.25–1.65 µm range shown), but more noise, polarization dependence and crosstalk *[last three typical]*.
- **EDFA (erbium-doped fiber amplifier):** silica core lightly doped with Er³⁺; 10–30 m of doped fiber; low coupling loss; output band about 1530–1560 nm (C-band; L-band versions exist). Three-level pumping: the pump lifts ions to E₃, they relax to E₂, and the signal stimulates E₂ → E₁ emission near 1.54 µm. Pump photon energy must be higher, so pump λ < signal λ. Pump wavelengths 532, 670, 807, **980** and **1480 nm** (980 and 1480 are used in practice).
- Pumping directions: co-directional (better noise), counter-directional (higher gain), dual.
- **Saturation:** the output signal cannot exceed what the pump supplies (energy conservation), so gain drops for large input. Gain rises with pump power; there is an optimum fiber length; too long a fiber gives loss.
- **ASE (amplified spontaneous emission):** spontaneous photons are amplified too, forming a broad noise floor in the output spectrum (shown on the slides around the signal). This is amplifier noise *[noise figure from Senior]*.
- Other amplifiers on the slide figure: Raman and Brillouin amplifiers, optical parametric amplifiers.

### 11.2 Formulas

| Formula | Symbols and units | Use when |
|---|---|---|
| G = exp(ḡL), ḡ = g − α *[slides]* | L active length; g, α per length | SOA single-pass gain |
| g = g₀/(1 + I/I_s) *[slides]* | g₀ unsaturated gain, I_s saturation intensity | gain saturation |
| G = exp[(g₀/(1 + I/I_s) − α) L] *[slides]* | | saturated SOA gain |
| G(dB) = 10 log₁₀(e) ḡL = 4.34 ḡL | | quick dB form |
| P_s,out ≤ P_s,in + (λ_p/λ_s) P_p,in *[slides]* | W | EDFA output limit |
| PCE = (P_s,out − P_s,in)/P_p,in ≤ λ_p/λ_s ≤ 1 *[slides]* | — | power conversion efficiency |
| G ≤ 1 + λ_pP_p,in/(λ_sP_s,in) *[slides]* | — | max gain |
| P_s,in ≤ (λ_p/λ_s)P_p,in/(G − 1) *[slides]* | W | largest input for a required gain |
| NF = SNR_in/SNR_out, ideal ≥ 3 dB *[Senior; typical]* | dB | amplifier noise figure |

### 11.3 Typical values
- EDFA gain 30–40 dB with low noise; pump 50–100 mW *[slides]*. Saturated output +17 to +23 dBm; NF 4.5–6 dB (typical values).
- In-line EDFA spacing 50–100 km on long-haul and submarine links (typical).
- SOA example (Senior): ḡ = 200 m⁻¹ and 30 dB gain need L = 30/(4.34 × 200) ≈ 34.6 mm.

### 11.4 Worked example (slide example)
EDFA pumped with 100 mW at 980 nm, signal at 1550 nm.
- P_in = 1 mW: P_out ≤ 1 + (980/1550) × 100 = 64.2 mW → G_max = 64.2 ≈ 18 dB.
- For G = 30 dB (1000): P_s,in ≤ (0.632 × 100 mW)/999 = 63.3 µW = −12 dBm.

### 11.5 Exam traps
- λ_p/λ_s < 1 because the pump photon has more energy.
- A big input signal kills the gain: check saturation before claiming 30 dB.
- Convert 30 dB to 1000, not 30.

---

## 12. Optical devices (syllabus weeks 14–15)

Only the amplifier deck was found for this block. The syllabus also names **filters, switches, multiplexers and demultiplexers**. Standard points (Senior Ch 5 and 10, typical values):
- **WDM mux/demux:** thin-film filters, arrayed waveguide gratings (AWG), fiber Bragg gratings. ITU DWDM grid around 193.1 THz with 100 GHz (≈ 0.8 nm) or 50 GHz spacing; CWDM uses 20 nm spacing.
- Wavelength spacing ↔ frequency spacing: Δλ = λ²Δν/c (100 GHz at 1550 nm ≈ 0.8 nm).
- **Couplers/splitters:** a 1:N ideal splitter loses 10 log₁₀N dB (1:32 ≈ 15 dB; real ≈ 17 dB).
- **Circulators and isolators** route or block backward light (used in OTDR/DAS front ends and in EDFAs).
- **Optical switches** (MEMS, thermo-optic) and **ROADMs** add/drop wavelengths.
- **FBG** reflects λ_B = 2n_eff Λ: the same physics as the DFB laser grating (Section 9).

---

## 13. Optical power budgeting (syllabus weeks 16–17)

No deck for this topic was found in the course folder at the time of writing. The course's own tools (dB/dBm arithmetic, α_dB L, Fresnel and splice losses, B_T ≤ 1/(2τ), amplifier gain, receiver sensitivity) are exactly what Senior's Chapter 12 budgeting uses. Present it this way:

### 13.1 Power budget *[Senior method]*
P_s − P_r = α_f L + α_j L + α_cr + M_a, all in dB/dBm, where
- P_s: source power launched into the fiber (dBm); P_r: receiver sensitivity at the required BER (dBm);
- α_f: fiber loss (dB/km); α_j: average splice loss per km (dB/km); α_cr: total connector loss (dB);
- M_a: system (safety) margin for ageing, temperature, repairs, typically 6–7 dB (Senior); 3 dB minimum in many designs (typical).
If amplifiers are present, add their gains on the left-hand side. Margin left over = (P_s − P_r) − (sum of losses).

### 13.2 Rise-time (bandwidth) budget *[Senior method]*
t_syst = 1.1 √(t_tx² + t_n² + t_c² + t_rx²), where t_tx and t_rx are transmitter and receiver rise times, t_n intermodal and t_c chromatic (intramodal) pulse spread over the link. Requirement: t_syst ≤ 0.7/B_T for NRZ and ≤ 0.35/B_T for RZ.

### 13.3 Worked example (illustrative, typical values)
1550 nm DFB at 0 dBm into 80 km of SMF, PIN receiver with sensitivity −28 dBm at 2.5 Gb/s.
- Losses: fiber 80 × 0.22 = 17.6 dB; splices every 4 km (19 × 0.05) ≈ 1.0 dB; two connectors 1.0 dB → 19.6 dB.
- Available: 0 − (−28) = 28 dB. Margin = 28 − 19.6 = 8.4 dB ≥ 6 dB → power-limited budget passes.
- Rise time: t_tx = 0.1 ns, t_rx = 0.15 ns, chromatic 17 × 80 × 0.1 nm = 0.136 ns, no modal term → t_syst = 1.1√(0.1² + 0.15² + 0.136²) ≈ 0.25 ns ≤ 0.7/2.5 Gb/s = 0.28 ns → passes (just).

### 13.4 Traps
- Use receiver **sensitivity** (minimum power), not overload power.
- Keep everything in dB/dBm and add; do not multiply dB values.
- State whether the link is loss-limited or dispersion-limited; that is the key engineering conclusion.

---

## 14. How the course shows up in term-project systems

Use this section to make every block on a system diagram point to a chapter and one formula with real numbers. A slide that says "Block → Chapter → formula → our number" looks clearly "from EE 420".

### 14.1 Generic block → chapter → formula map

| Block | Chapter | Formula to show | Typical number to quote |
|---|---|---|---|
| Light source (LED/laser) | Ch 6–7 (Sections 7–9) | λ = 1.24/E_g; FSR Δλ = λ²/(2nL); g_th; P_int = η_int(hν/e)i | DFB 1550 nm, mW level, linewidth MHz (kHz for sensing) |
| Modulator / drive | Ch 6–7 LEDs (Section 8); Ch 3 bit rate | f_e,3dB = 1/(2πτ_t); B_T ≤ 1/(2τ); NRZ 2B, RZ B | LED tens of MHz; lasers GHz |
| Coupling into fiber | Ch 2 ray/wave (Sections 2–3) | NA = √(n₁² − n₂²); R = f·NA; Gaussian W₀′ = λf/(πW₀) | SMF NA ≈ 0.13 |
| Fiber type | Ch 2 wave (Section 3) | V = 2πa·NA/λ < 2.405; λc | SMF single-mode above ~1.26 µm |
| Fiber loss | Ch 3 attenuation (Section 4) | α_dB L; P(L)_dBm = P(0)_dBm − α_dB L; Rayleigh ∝ λ⁻⁴ | 0.2 dB/km at 1550 nm |
| Bends, cabling | Ch 3 (Section 4) | Rc formula | keep radius above a few cm (typical) |
| Pulse spreading | Ch 3 dispersion (Section 5) | σ_m = σ_λLM; σ_s; B_T(max) ≈ 0.2/σ | D ≈ 17 ps/(nm·km) SMF |
| Splices, connectors | Ch 4–5 (Section 6) | r and Fresnel loss; splice loss in dB | 0.05 dB fusion, 0.3–0.5 dB connector |
| Amplifier | Ch 10 (Section 11) | G = P_out/P_in; P_s,in ≤ (λ_p/λ_s)P_p/(G − 1) | EDFA 20–30 dB, 980/1480 nm pump |
| Mux/demux, splitters | Optical devices (Section 12) | Δλ = λ²Δν/c; 10 log N | 100 GHz = 0.8 nm; 1:32 = 15 dB |
| Detector | Ch 8 (Section 10) | R = ηeλ/(hc); SNR with shot/dark/thermal; B_m = v_d/(2πw) | InGaAs ≈ 1 A/W |
| Whole link | Power budgeting (Section 13) | P_s − P_r = Σ losses + margin; rise-time budget | margin ≥ 6 dB |

### 14.2 Fiber sensing systems

All distributed sensors launch light into an ordinary SMF and analyse what comes back. Use these course links.

**Physics map (which scattering does what):**

| Effect | Course hook | Sensed quantity | Typical shift / level |
|---|---|---|---|
| Rayleigh (elastic, same λ) | Ch 3 attenuation (scattering ∝ λ⁻⁴) | loss and breaks (OTDR); vibration/acoustics via phase (DAS) | backscatter ≈ −82 dB for a 1 ns pulse at 1550 nm (typical) |
| Raman (inelastic, ±13.2 THz) | Ch 3 nonlinear scattering; Ch 7 photon energy | temperature (DTS) | anti-Stokes/Stokes ratio changes ≈ 0.7%/K at 300 K |
| Brillouin (inelastic, ≈ 11 GHz at 1550 nm) | Ch 3 nonlinear scattering | temperature and strain (BOTDR/BOTDA) | ≈ 1 MHz/K, ≈ 0.05 MHz/µε (typical values) |
| Bragg reflection (FBG) | Ch 6–7 DFB grating, Ch 10 devices | point strain/temperature | λ_B = 2n_eff Λ; ≈ 10 pm/K, ≈ 1.2 pm/µε at 1550 nm (typical) |

**Sensing relations (from the worked example, all derived from course formulas):**

| Relation | Symbols | Course origin |
|---|---|---|
| z = c t / (2n) | t round-trip time of the echo, n group index (≈ 1.468 at 1550 nm, typical), c = 3×10⁸ m/s | c = c₀/n (Ch 2); factor 2 for out-and-back |
| Δz = c τ / (2n) | τ pulse width; spatial resolution | same; two echoes closer than Δz overlap (like ISI in Ch 3) |
| T_rt = 2nL/c → f_p,max = c/(2nL) | L fiber length; only one pulse in the fiber at a time | Ch 2 velocity |
| f_sense,max = f_p/2 = c/(4nL) | Nyquist limit on the vibration frequency each point can report | sampling theorem; analogous to B_T vs B (Ch 3) |
| P_bs(dB, rel. launch) ≈ −82 dB + 10 log₁₀(τ/1 ns) | backscatter level just after the launch | Rayleigh scattering (Ch 3); longer pulse = more energy but worse Δz |
| P_echo(z)_dBm = P_launch,dBm + P_bs(dB) − 2α_dB z | round-trip attenuation | α_dB L, dBm arithmetic (Ch 3) |
| R(T) = I_aS/I_S = (λ_S/λ_aS)⁴ exp(−hΔν/(k_BT)) | Δν ≈ 13.2 THz in silica; T in K | E = hν (Ch 6); Rayleigh-type λ⁻⁴ factor (Ch 3) |
| ν_B = 2 n V_a / λ | V_a ≈ 5960 m/s acoustic velocity | wave optics k = 2πn/λ (Ch 2) |
| λ_B = 2 n_eff Λ | Λ grating period | Bragg condition (Ch 6–7 DFB) |

**Worked sensing example (the worked example's TTRA DAS numbers):** n = 1.468, 100 ns pulse, 70 km unit, 0.2 dB/km.
- Δz = 3×10⁸ × 100×10⁻⁹/(2 × 1.468) = 10.2 m.
- T_rt = 2 × 1.468 × 70×10³/3×10⁸ = 685 µs → f_p ≤ 1.46 kHz → highest vibration frequency ≈ 0.73 kHz (≈ 1.02 kHz for a 50 km unit). Digging is low-frequency, so long units still catch it.
- Backscatter for 100 ns: −82 + 10 log₁₀(100) = −62 dB below the launch. Round-trip fiber loss at 70 km ≈ 28 dB plus ≈ 2 dB of joints ≈ 30 dB. With a typical +20 dBm (100 mW) peak launch: echo ≈ 20 − 62 − 30 = −72 dBm ≈ 63–67 pW.
- Ch 8 check: with R ≈ 1 A/W, I_p ≈ 67 pA; a direct-detection front end at a ≈ 10 MHz bandwidth is thermal-noise limited and gives SNR well below 1 per pulse, so real DAS uses coherent detection and averaging (the worked example's estimate: about −11 dB single-pulse SNR).
- DTS check: at 300 K with a 1550 nm pump, λ_S ≈ 1663 nm and λ_aS ≈ 1451 nm; R ≈ 0.21 and changes about 0.7% per K, so measuring 1 K needs about 0.7% intensity precision (many averages).

**Block map for a distributed sensor (OTDR / DAS / DTS / BOTDA):**

| Block | What it is | Chapter | Formula to show |
|---|---|---|---|
| Source | narrow-linewidth laser (DAS: kHz linewidth; DTS: broader pulsed laser) | Ch 6–7 lasers | coherence length L_coh ≈ c/(nΔν); FSR/DFB Bragg |
| Pulse modulator | AOM/SOA gate making ns pulses | Ch 10 SOA; Ch 3 | Δz = cτ/(2n) |
| Booster | EDFA to raise peak power | Ch 10 | P_s,out ≤ P_s,in + (λ_p/λ_s)P_p |
| Circulator | sends pulse out, backscatter to receiver | devices (Section 12) | insertion loss in dB |
| Sensing fiber | standard SMF in a cable or duct | Ch 2–3 | α_dB, Rayleigh ∝ λ⁻⁴, round-trip 2α_dB z |
| Joints | fusion splices, APC connectors | Ch 4–5 | Fresnel r; reflection spikes in the trace |
| Optical filter | separates Stokes/anti-Stokes (DTS) or Brillouin line | devices | Δλ = λ²Δν/c |
| Detector | InGaAs PIN or APD (+ coherent mixing) | Ch 8 | R = ηeλ/(hc); SNR with M and F(M) |
| Budget | does the echo at the far end clear the noise? | Section 13 | P_echo(z)_dBm vs sensitivity; T_rt sets pulse rate |

An **OTDR trace** is the cleanest course picture: a straight sloping line in dB (slope = 2α_dB per km, so the instrument shows α_dB after halving the round trip), step drops at splices, spikes at connectors (Fresnel), and a large spike at the fiber end. It is Section 4.4 and Section 6 drawn as one plot.

### 14.3 Communication systems

| System | Blocks and the chapter formulas to show | Typical values to quote |
|---|---|---|
| **DWDM long-haul** | DFB lasers on the ITU grid (Ch 6–7: λ_m, Bragg); mux (Δλ = λ²Δν/c); SMF loss and dispersion (Ch 3: α_dB L, D L Δλ); EDFA booster/in-line/pre-amp (Ch 10: G, PCE, saturation); demux; InGaAs receiver (Ch 8); budget per span (Section 13) | 0.8 nm spacing; spans 80–100 km of 16–22 dB; EDFA 20–25 dB; C-band 1530–1565 nm |
| **PON (FTTH, GPON/XGS-PON)** | 1310 nm up / 1490 nm (or 1577 nm) down lasers; passive 1:32 or 1:64 splitter (10 log N); SMF ≤ 20 km; APD receivers at the ONU/OLT; budget classes | 1:32 ≈ 15 dB ideal, ≈ 17 dB real; GPON class B+ budget 28 dB (typical) |
| **Submarine** | repeaters with EDFAs every 50–100 km powered over the cable; low-loss large-area fiber; dispersion management; budget per span repeated thousands of km | EDFA gain ≈ span loss ≈ 10–20 dB (typical); 0.15–0.17 dB/km ultra-low-loss fiber (typical) |
| **Data centre** | 850 nm VCSELs over OM3/OM4 MMF (Ch 2 modal dispersion, B×L; Ch 3 multimode loss) for ≤ about 100 m; 1310 nm lasers over SMF for 500 m–2 km; PIN detectors; short budgets dominated by connectors (Ch 4–5) | MMF ≈ 3 dB/km at 850 nm; connector 0.3–0.5 dB; Rayleigh ≈ 11× stronger at 850 than 1550 nm |

### 14.4 Checklist for a "from the course" project deck
1. One system diagram where each block is labelled with its chapter.
2. At least one number per major chapter, computed with the course symbols (θc/NA/V, α_dB L, σ or Δτ, Fresnel or splice loss, λ = 1.24/E_g or g_th, R and SNR, EDFA gain).
3. A power budget table (Section 13) and, if relevant, a rise-time or dispersion check.
4. Label your own calculations as "our calculation" and textbook constants as "typical value".
5. Use course units: dB/km, dBm, ps/(nm·km), A/W, MHz·km.

---

## 15. Formula quick sheet

Columns: formula · symbols · units · chapter. "S" marks formulas on an official exam formula sheet.

| Formula | Symbols | Units | Ch |
|---|---|---|---|
| c₀ = λ₀f; c = c₀/n; λ = λ₀/n (S) | n index | m/s, m | 2 |
| n₁ sin θ₁ = n₂ sin θ₂ (S) | angles from normal | ° | 2 |
| θc = sin⁻¹(n₂/n₁) (S) | n₁ > n₂ | ° | 2 |
| NA = n₀ sin θa = √(n₁² − n₂²) ≈ n₁√(2Δ) (S, first two) | Δ = (n₁−n₂)/n₁ | — | 2 |
| Δt ≈ n₁LΔ/c; B_T = 1/(2Δt) (S, first) | L length | s, bit/s | 2–3 |
| 1/s_o + 1/s_i = 1/f; \|M_T\| = s_i/s_o = θ_o/θ_i (S) | distances | m | 2 |
| ρs = 1.22λf/D (S) | D lens diameter | m | 2 |
| W(z) = W₀√(1+(z/z₀)²); z₀ = πW₀²/λ; θ₀ = λ/(πW₀) (S) | W₀ waist radius | m, rad | 2 |
| V = 2πa·NA/λ; single-mode V < 2.405 (S, first) | a core radius | — | 2 |
| λc = 2πa·NA/2.405 (S) | | m | 2 |
| M_s ≈ V²/2; M_g ≈ (V²/2)p/(p+2) (S) | p profile | modes | 2 |
| α_dB L = 10 log₁₀(P_i/P_o) (S) | α_dB | dB/km | 3 |
| P_dBm = 10 log₁₀(P/1 mW) (S) | | dBm | 3 |
| P(L)_dBm = P(0)_dBm − α_dB L | | dBm | 3 |
| Rayleigh ∝ λ⁻⁴ | | — | 3 |
| Rc ≈ 3n₁²λ/[4π(n₁²−n₂²)^(3/2)] | bend radius | m | 3 |
| B_T ≤ 1/(2τ); RZ B_T = B, NRZ B_T = 2B (S) | τ broadening | bit/s | 3 |
| B_T(max) ≈ 0.2/σ | σ rms | bit/s | 3 |
| N_g = n₁ − λ dn₁/dλ; v_g = c/N_g; τ_m = LN_g/c (S) | | —, m/s, s | 3 |
| M = (λ/c)\|d²n₁/dλ²\| (S) | | ps/(nm·km) | 3 |
| σ_m = σ_λ L M (S) | σ_λ nm, L km | ps | 3 |
| σ_s = Ln₁Δ/(2√3c) = L·NA²/(4√3n₁c) (S, first) | | s | 3 |
| σ_T = √(σ_m² + σ_s²) (S) | | s | 3 |
| Δτ = \|D\| L Δλ | D ps/(nm·km) | ps | 3 (Senior) |
| r = ((n₁−n₂)/(n₁+n₂))²; T = 4n₁n₂/(n₁+n₂)² (S) | | — | 4–5 |
| Loss_Fres = −10 log₁₀(1 − r) (S) | per interface | dB | 4–5 |
| SMF lateral loss ≈ 4.34(y/w)² | y offset, w mode radius | dB | 4–5 (Senior) |
| E = hν; E(eV) = 1.24/λ(µm) (S) | | J, eV | 6 |
| Φ = P/(hν); n̄ = E/(hν) (S) | | photons/s | 6 |
| pn = n_i² | | m⁻⁶ | 6 |
| E_g(AlGaAs) = 1.424 + 1.266x + 0.266x² | x Al fraction | eV | 6–7 |
| E_g(InGaAsP) = 1.35 − 0.72y + y² | y As fraction, y = 2.2x | eV | 6–7 |
| τ_t = τ_rτ_nr/(τ_r + τ_nr); η_int = τ_nr/(τ_r + τ_nr) (S) | lifetimes | s, — | 6–7 |
| P_int = η_int(hν/e)i (S) | i current | W | 6–7 |
| η_ext = η_ext1η_ext2 ≈ [n₂²/(4n₁²)]·4n₁n₂/(n₁+n₂)² (S) | | — | 6–7 |
| EQE = η_int η_ext (S) | | — | 6–7 |
| P_o(ω)/P_o,DC = 1/√(1 + (ωτ_t)²) (S) | ω = 2πf | — | 6–7 |
| f_e,3dB = 1/(2πτ_t); f_o,3dB = √3/(2πτ_t) (S) | | Hz | 6–7 |
| λ_m = 2nL/m; Δλ = λ²/(2nL); Δν = c/(2nL) | L cavity | m, Hz | 6–7 lasers |
| g_th = α + (1/(2L)) ln(1/(r₁r₂)) | | cm⁻¹ | 6–7 lasers |
| g_th = β̄ J_th; I_th = J_th × area | | A/cm², A | 6–7 lasers |
| η_D = (dP/dI)(e/hν); η_ep = η_T E_g/V | | — | 6–7 lasers |
| λ_B = 2n_eff Λ | grating period | m | 6–7, 10 (Senior) |
| λ_c(µm) = 1.24/E_g(eV) | cutoff | µm | 8 |
| η = (I_p/e)/(P_o/hν); R = ηeλ/(hc) | | —, A/W | 8 |
| B_m = v_d/(2πw); C_j = ε₀ε_rA/w | w depletion width | Hz, F | 8 |
| ⟨i_shot²⟩ = 2eI_pB; ⟨i_D²⟩ = 2eI_DB; ⟨i_T²⟩ = 4k_BTB/R_L | | A² | 8 |
| SNR = I_p²/[2e(I_p+I_D+I_L)B + 4k_BTB/R_L] | | — | 8 |
| SNR_APD = (MI_p)²/[2e(I_p+I_D)BM²F(M) + 4k_BTB/R_L] | M gain, F excess noise | — | 8 (Senior) |
| t_r ≈ 0.35/B | rise time | s | 8, 12 (Senior) |
| G = exp((g − α)L); g = g₀/(1 + I/I_s) | | — | 10 |
| P_s,out ≤ P_s,in + (λ_p/λ_s)P_p,in; PCE ≤ λ_p/λ_s | | W | 10 |
| P_s,in ≤ (λ_p/λ_s)P_p,in/(G − 1) | | W | 10 |
| Δλ = λ²Δν/c; splitter loss = 10 log₁₀N | | m, dB | devices |
| P_s − P_r = α_fL + α_jL + α_cr + M_a | | dB | 12 budget (Senior) |
| t_syst = 1.1√(Σt_i²) ≤ 0.7/B_T (NRZ) | | s | 12 budget (Senior) |
| z = ct/(2n); Δz = cτ/(2n); f_p ≤ c/(2nL); f_sense ≤ c/(4nL) | n group index | m, Hz | sensing (2–3) |
| P_bs ≈ −82 dB + 10 log₁₀(τ/1 ns) (rel. launch, 1550 nm) | τ pulse width | dB | sensing (3) |
| I_aS/I_S = (λ_S/λ_aS)⁴ exp(−hΔν/(k_BT)) | Δν ≈ 13.2 THz | — | sensing (3, 6) |

---

## 16. Typical values to quote

| Quantity | Value | Source |
|---|---|---|
| Silica fiber loss at 1550 nm | ≈ 0.2 dB/km (≈ 4.5%/km) | slides |
| SMF loss at 1310 nm / MMF at 850 nm | ≈ 0.35 dB/km / ≈ 2.5–3 dB/km | typical |
| Water (OH⁻) absorption peak | ≈ 1.38–1.39 µm | slides figure / typical |
| Core / cladding index | 1.45–1.48 / slightly lower (Δ ≈ 0.3–1%) | slides |
| Group index at 1550 nm (SMF) | ≈ 1.468 | typical |
| SMF core / MFD at 1550 nm / cladding | 8–9 µm / ≈ 10.4 µm / 125 µm | typical |
| SMF NA | ≈ 0.12–0.14 | slides example / typical |
| SMF chromatic dispersion | ≈ 17 ps/(nm·km) at 1550, ≈ 0 at 1310 nm | typical |
| B×L: SI-MMF / GI-MMF / SMF | 20 MHz·km / 1 GHz·km / 100 GHz·km | slides |
| Fresnel glass–air | 4%, 0.177 dB | slides |
| Fusion splice / mechanical / connector | 0.02–0.1 / 0.1–0.5 / 0.2–0.5 dB | typical |
| LED spectral width | tens of nm (can exceed 100 nm) | slides |
| Laser spectral width | few nm (FP) down to pm; DFB MHz linewidth | slides / typical |
| GaAs facet reflectivity | ≈ 0.32 | slides |
| InGaAs PIN responsivity at 1550 nm | ≈ 0.9–1.0 A/W (η ≈ 0.8) | slides figure / typical |
| Si responsivity peak | ≈ 0.5–0.6 A/W near 0.85–0.9 µm | slides figure |
| InGaAs dark current | ≈ 1–10 nA | slides example / typical |
| EDFA gain / pump power | 30–40 dB / 50–100 mW | slides |
| EDFA pump wavelengths | 980 and 1480 nm (also 532, 670, 807 listed) | slides |
| EDFA band / fiber length | ≈ 1530–1560 nm / 10–30 m | slides |
| EDFA noise figure | ≈ 4.5–6 dB (≥ 3 dB ideal) | typical |
| Rayleigh backscatter (1550 nm) | ≈ −82 dB for a 1 ns pulse | typical |
| Raman shift in silica | ≈ 13.2 THz (≈ 440 cm⁻¹) | typical |
| Brillouin shift at 1550 nm | ≈ 10.8–11 GHz; ≈ 1 MHz/K, ≈ 0.05 MHz/µε | typical |
| FBG sensitivity at 1550 nm | ≈ 10 pm/K, ≈ 1.2 pm/µε | typical |
| System margin in budgets | 6–7 dB (Senior), ≥ 3 dB | Senior / typical |

---

## 17. Sources and gaps

**Sources actually read** (the student's Term 261 course folder):
- `EE 420 Syllabus Term 261.pdf` (week plan, grading, policies).
- Decks (text plus Office-math equations extracted from slide XML): `Course Content\EE 420 Ray Optics (Updated August 26).pptx`, `Course Content\EE 420 Practice on Ray Optics (1).pptx`, `Course Content\EE 420 Wave Optics.pptx`, `Course Content\EE 420 Chapter 3 - Transmission in Optical Fibers.pptx`, `Course Content\EE 420 Chapter 3 - Dispersion.pptx`, `Course Content\EE 420 Chapter 4 and 5.pptx`, `Course Content\Lecture Notes\EE 420 Chapter 6 - Part 1 - Semiconductors.pptx`, `...\EE 420 Chapter 6 and 7 - Part 2 - LEDs (updated 2026-10-19).pptx`, `...\EE 420 Chapter 6 and 7 - Part 3 - Lasers.pptx`, `...\EE 420 Chapter 8 - Photodetectors (updated 2026-11-11).pptx`, `...\EE 420 Chapter 10 - Optical Amplifiers.pptx`. Selected picture-only slides of the detector, laser and amplifier decks were viewed (Senior Examples 6.3, 6.5, 6.6, 8.1, 8.2, 8.5, SOA length example, EDFA levels and spectra, amplifier gain-bandwidth figure).
- The official exam formula sheets of the term.
- The student's own study packs (formula sheet, block diagrams, lecture briefs, worked examples), converted to text and searched for exam traps.
- The worked example's Full Plan (`examples/leak-detection-ttra/Full_Plan.md`) for the sensing numbers.

**Gaps (not in the course material found; filled with Senior or typical values and labelled):**
- Many slide equations and all figures are pictures; formulas were recovered from Office-math text, the official sheets and the study packs. Picture-only slides not individually inspected include: GRIN profile and ray figures, the attenuation spectrum (absorption and OH peak figure), dispersion derivation slides, the fiber misalignment figure, the fiber-manufacturing slide (heading only), fusion-splicing pictures, laser gain/spectrum figures, and the photodetector comparison table (slide 32, table of λ, R, I_D, rise time, bandwidth for Si/Ge/InGaAs; values not extracted).
- Not covered by any deck found: mode-field diameter, misalignment-loss formulas, preform/drawing details (MCVD/OVD/VAD), microbending, chromatic dispersion parameter D for SMF, DFB/DBR theory and linewidth, APD gain and excess noise, amplifier noise figure, optical filters/switches/mux, and **power budgeting** (syllabus weeks 16–17; no deck or notes in the folder yet). Sections 3, 6, 9, 10, 11, 12 and 13 fill these from Senior and mark them.
- OTDR, DAS, DTS, Brillouin and FBG sensing are not part of the course decks; Section 14 links them to course formulas. Their constants are typical values.
