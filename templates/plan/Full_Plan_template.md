# <Topic> — Full Plan (v1)

**Course:** EE 420 Optical Fiber Communications, Term <nnn>, <Instructor>
**Presenter(s):** <Name(s)> (<individual / pair / trio> → **<7 / 12 / 15>-minute talk** + Q&A)
**Required output:** slides as PDF on Blackboard by <date>. The live demo and videos are extra.

> <One line on the version history, e.g. "v1 is a design case; v2 replaced it with the documented real deployment.">

---

## 1. The story

<3–5 sentences: the real system, the problem it solves, the fiber idea that solves it, and the one surprising fact
the audience will remember.>

## 2. Facts and where they come from

| Fact | Source |
|---|---|
| <fact from the case> | <source short name, year> |
| <fact> | <source> |

**Not in any source (do not claim):** <owner details, accuracies, rates, locations that are unknown>.

> REAL · CITED: <the main source with full citation and link>.

## 3. Course check (our calculations, labelled on the slides)

| Quantity | Formula | Value | Course chapter |
|---|---|---|---|
| <e.g. spatial resolution> | <Δz = cτ/2n> | <10.2 m for 100 ns> | <Ch 3> |
| <…> | | | |

**Key insight:** <the one thing the numbers show about the design, e.g. a trade-off the real system had to make>.

> OUR CALCULATION: every number above comes from course formulas with typical values (n ≈ 1.468, …), not from the
> case study.

## 4. Slides (9 + 2 hidden; the default story from SKILL.md)

| # | Slide | Main visual | Honesty label | Time |
|---|---|---|---|---|
| 1 | Title: "<title>" | <photo / AI illustration> | | 0:15 |
| 2 | The case: <…> | <map> | REAL · CITED | 0:50 |
| 3 | Physics: <…> | <diagram> | | 0:50 |
| 4 | The system: every block with its chapter | <block chain> | | 0:45 |
| 5 | How it was deployed + course check | <layout + native chart> | REAL / OUR CALCULATION | 0:50 |
| 6 | Real results | <case figures> | REAL · CITED | 0:40 |
| 7 | The real evidence, field by field | <one real figure, numbered callouts> | REAL · CITED | 0:35 |
| 8 | Live demo | <demo still + button> | SIMULATION | 1:15 |
| 9 | Limits and takeaway | <…> | | 0:40 |
| B1 | Hidden: <likely Q&A topic> | | | — |
| B2 | Hidden: <likely Q&A topic> | | | — |

Total: 6:40 (20 s buffer under 7:00).

## 5. Live demo (`Demos/<demo>.html`)

**Left:** <the real world in 3D>. **Right:** <what the instrument / control room sees>.
**Event 1 (<key>):** <start → measurement signature → decision>. **Event 2 (<key>):** <…>.

> SIMULATION: built for this talk, following the real layout; not real data.

## 6. Photos and illustrations

| Slot | What | Where from | Label |
|---|---|---|---|
| Title | <…> | <search / AI prompt in Photos/_prompts.md> | AI ILLUSTRATION |
| Slide 2 | <…> | <source> | REAL · CITED |

## 7. Q&A preparation (top 5; full list in `Q&A prep.md`)

1. <question> → <≤ 3-sentence answer> (<lecture>)
2. <…>

## 8. Files

```
<Project folder>/
  Deck/<name>.pptx · .pdf        (build: Deck/_build/slides.py then export.ps1)
  Demos/<demo>.html · lib/ · assets/
  Photos/
  Videos/                         (optional)
  <Topic> - Full Plan.md · <Topic> - Executive Plan.pdf
```

## 9. Checkpoints

| # | Checkpoint | Status |
|---|---|---|
| 1 | Plan + executive PDF approved | <date> |
| 2 | Deck draft reviewed | |
| 3 | Photos chosen | |
| 4 | Demo approved | |
| 5 | Videos (optional) | |
| 6 | USB folder + rehearsal | |
