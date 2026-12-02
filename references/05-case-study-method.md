# Case study method: research, honesty, and the plan

## 1. Find real deployments first
1. Search in **English and Arabic**, standard mode first, extended mode for niche facts. Typical queries:
   `<technology> <application> installed <country> km`, `<operator> fibre optic <sensing> pipeline`,
   vendor case studies (AP Sensing, OptaSense, Silixa, Luna, Fotech, Huawei/ZTE for comms), operator news
   (Aramco, SWCC, SEC, Saudi Railways, NEOM, STC), trade press (World Pipelines, Pipeline Technology Journal),
   academic papers (Sensors, Optics Express) for lab evidence.
2. For each candidate record: name, place, operator (if named), length/scale, technology, what is detected,
   numbers, date, **source type** (operator, government, vendor, press, paper).
3. Fetch the key pages (use a web-fetch subagent; ask it for facts only, quoting numbers exactly, and to say
   what is NOT stated). If a PDF case study exists, save it to `Photos/<case> (source)/` and extract figures with
   PyMuPDF (they are often the best real images you'll get).
4. Rank candidates: documented detail > closeness (Saudi/GCC) > fit to the topic > figures available.
5. Present the top 2–3 to the student with REAL / VENDOR CLAIM / NOT FOUND for each, and recommend one.

### Grading a source
| Type | Trust | Slide wording |
|---|---|---|
| Operator / government | high | "REAL · CITED" |
| Peer-reviewed / lab paper | high for the lab setup | "LAB" tag |
| Vendor case study / press release | medium — real but marketing | "REAL (vendor case study)" or "VENDOR CLAIM" |
| Trade press repeating a vendor | medium–low | cite the vendor original |
| National press quoting a government agency (e.g., SPA) | medium–high for what the agency said | "REAL · CITED" for the announcement; name the agency |
| Contract / award announcement, no evidence of operation | real for the award only | "REAL · CITED: contract awarded <year>"; planned capabilities = "VENDOR CLAIM"; never say "in operation" |
| Wikipedia / blogs | for orientation only | cite the primary source instead |

## 2. The honesty system (hard rule)
Tag each fact: **REAL · CITED**, **VENDOR CLAIM**, **OUR CALCULATION**, **CASE DESIGN**, **SIMULATION**,
**AI ILLUSTRATION**. Keep a "**not in the sources — don't claim**" list (in the worked example: owner name, units
per substation, exact location of an intermediate town, detection distance, location accuracy, false-alarm rate).
If the student asks "can we just say it happened?", the answer is no, and explain why: the Q&A will ask for the
source; "the technology is approved and used; applying it here is my design" is stronger.

**Lesson from the worked example:** the first plan was a hypothetical design on Saudi Arabia's East–West crude
pipeline (real pipeline, real vendor approval of the technology, but no source saying it was installed there).
The student asked "has this been implemented?" — research found the **TTRA water line** (Taif → Abu Raka → Al Baha,
~210 km) with a published case study (6 DAS units, cable at 2 o'clock, 12 digging tests, real alarms). The talk
switched to it and became much stronger. Always look for a documented case before designing one.

## 3. Course check (OUR CALCULATION)
Pick 3–6 numbers the audience can verify with course formulas and compute them in a script (keep it in
`Deck/_build/`). For backscatter sensing the worked example used:
- Resolution `Δz = c·τ / 2n` (100 ns → 10.2 m); location `z = c·t / 2n` (250 µs → 25.5 km)
- Round trip `T = 2nL/c` (70 km → 685 µs) → max pulse rate `1/T` → highest sensed frequency `1/(2T)` (0.73 kHz)
- Loss budget: `20 dBm − 62 dB (backscatter, 100 ns) − 2 × 0.2 dB/km × L − splices` → ≈ −72 dBm ≈ 67 pW
- Receiver SNR (Ch 8) for one pulse → why averaging / coherent detection are needed
The insight that tied the talk together came from this check: long sensing sections only hear low frequencies,
which suits digging (low-frequency) and explains why leaks are confirmed with temperature. Look for one such
"aha" that connects the course formula to a real design choice.

## 4. The plan (Phase 3 deliverables)
- `Full Plan.md`: story in one paragraph, facts table with sources, course map (block → physics → chapter),
  course-check numbers, slide list with timing, demo concept, video concept, folder layout, open items,
  "don't claim" list. Template: `templates/plan/Full_Plan_template.md`.
- **Executive Plan** (branded PDF, 4–8 pages) for the student to read and forward: write
  `<Topic> - Executive Plan.md` from `templates/plan/Executive_Plan_template.md` (executive summary, KPI cards in a
  ```` ```kpi ```` block, the case, physics and course check, talk timeline, demo and videos, next steps, sources), then
  build it with `templates/plan/exec_plan_builder.py "<Topic> - Executive Plan.md" --subtitle "EE 420 · Term <nnn> · <Name>"`
  (Markdown → HTML → headless Chrome → PDF). The Full Plan can be built the same way if the student wants it as PDF.
- Checkpoint: "Read the PDF and tell me what to change." Expect changes; that's the point of a draft.
