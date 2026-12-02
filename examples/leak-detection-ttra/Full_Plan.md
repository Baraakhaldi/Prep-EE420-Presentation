# Pipeline Leak Detection — Full Plan (v2, TTRA water line)

**Course:** EE 420 Optical Fiber Communications, Term 261
**Presenter:** Baraa (individual → **7-minute talk** + Q&A)
**Required output:** slides as PDF on Blackboard. The live demo is extra.

> v1 of this plan used a design case on the East–West crude line. It was replaced because no source confirms a fiber system on that line. v2 explains a **real, documented deployment**.

---

## 1. The story

Saudi Arabia’s **Taif–Turubah–Ranyah–AlKhurmah (TTRA) water transmission system** carries desalinated water from Shoaiba (Red Sea coast) through Taif into the highlands. The part covered by the case study is about **210 km**: a **new 40-inch section from Taif to Abu Raka**, joined to the **existing line from Abu Raka to Al Baha**. The route passes through heavy construction, so the owner had a fiber-optic **Distributed Acoustic Sensing (DAS)** system installed to stop digging before damage and to detect and locate leaks. The talk explains how it was applied there and uses EE 420 to explain why it works.

## 2. Facts and where they come from

| Fact | Source |
|---|---|
| Route Taif → Abu Raka → Al Baha, ~210 km; new 40-in section Taif–Abu Raka joined to the existing line; water from Shoaiba; villages supplied | AP Sensing case study (2023, ed. 2025) |
| 6 single-channel **N5200A** DAS units, ranges **50 km and 70 km**, in **4 substations** (19-inch cabinets) | case study |
| One single-mode fiber per unit in a **72-fiber non-metallic cable**, in a duct at **2 o’clock, 15–30 cm** from the pipe wall | case study |
| Two SmartVision servers (one per section) → owner’s **SCADA via Modbus TCP/IP**; two workstations in the control centre; operators can listen to the fiber | case study |
| Intrusion = large, low-frequency ground vibration; **leaks = high-frequency signal + temperature change (DTGS)** | case study |
| **12 digging tests** across different soils; since commissioning, real trenching, jackhammering, asphalt breaking and road works detected and verified | case study |
| Aramco approved the same technology for crude pipelines (2020) | AP Sensing / OGN news |
| Abu Raka is a delivery point south of Taif on the Taif–Al Baha system | Sabq news on SWCC |

**Not in any source (do not claim):** owner’s name in text (the alarm screen shows an SWCC logo), which unit sits in which substation, exact Abu Raka location, detection distance, location accuracy, false-alarm rate.

## 3. Course check (our calculations, labelled on the slides)

| Quantity | Value |
|---|---|
| Resolution, 100 ns pulse | Δz = cτ/2n ≈ 10.2 m |
| Round-trip time, 70 km | ≈ 685 µs → ≤ 1.46 kHz pulse rate |
| Highest sound sampled | ≈ 0.73 kHz (70 km), ≈ 1.02 kHz (50 km) |
| Round-trip loss, 70 km | ≈ 30 dB |
| Echo at the receiver | ≈ −72 dBm ≈ 67 pW |
| Single-pulse SNR (direct detection) | ≈ 0.07 (−11 dB) → coherent detection / averaging needed |

**Key insight:** long units only sample low-frequency sound. Digging is low-frequency, so it fits; leak noise is higher, which is why the case study confirms leaks with temperature.

## 4. Slides (8 + 2 hidden)

| # | Slide | Time |
|---|---|---|
| 1 | Title: “A Fiber That Listens to a 210 km Water Line” | 0:15 |
| 2 | The TTRA line: map, 210 km, 40 in, water from Shoaiba, the construction threat | 0:50 |
| 3 | Physics: pulse and echo, Rayleigh / Raman / Brillouin, z = ct/2n, Δz = cτ/2n | 0:50 |
| 4 | Interrogator: every block with its chapter | 0:50 |
| 5 | How it was deployed + course check chart | 0:55 |
| 6 | What it saw: real digging-test waterfalls, real detections, real alarm screen | 0:45 |
| 7 | Live demo (simulation) | 1:15 |
| 8 | Limits, “beyond TTRA” (Aramco 2020), takeaway, sources | 0:40 |
| B1 | Hidden: receiver SNR at 70 km, coherent detection | — |
| B2 | Hidden: power budget for a 70 km unit | — |

## 5. Live demo (`Demos/3d_trench.html`)

40-in water pipe, cable at 2 o’clock, x-ray soil, DAS waterfall (km 36.9–37.9, 10 m bins), temperature trace, classifier, SCADA log. **E** digging → intrusion alarm · **L** leak → steady line + cold spot → LEAK alarm with km · **V** truck → ignored · **T** temperature view · **1/2/3** cameras · **R** reset. Runs offline (Three.js r158 and fonts bundled). Labelled a simulation.

## 6. Files

```
Project Presentation/
  Deck/Pipeline_Leak_Detection.pptx · .pdf     (build: Deck/_build/assemble.py then build_deck.py)
  Demos/3d_trench.html · lib/ · assets/
  Photos/TTRA case study (AP Sensing 2023)/    (PDF + figure crops used on slide 6)
  Photos/_Gemini prompts.md
  Pipeline Leak Detection - Executive Plan.pdf
```

## 7. Before presenting

1. Generate the Gemini images (title, trench) and save them in Photos with the given names.
2. Copy the whole folder to a USB, keeping Deck and Demos side by side.
3. Test the slide-7 button on the classroom PC (Chrome or Edge, F11).
4. Rehearse to 7:00.
