# KFUPM brand identity (distilled from the KFUPM Brand Guidelines v1.1, Jan 2025)

Use this for every slide, PDF, demo page and video. Assets are in `assets/brand/` and `assets/fonts/`.

## 1. Colours

| Role | Name | HEX | RGB | Use |
|---|---|---|---|---|
| Primary | **KFUPM Turquoise** | `#115F66` | 17-95-102 | dominant colour: titles, dark slides, blocks |
| Primary | **KFUPM Green** | `#009767` | 0-151-103 | highlights, "REAL" tags, takeaway boxes, matrix |
| Primary | **KFUPM Beige** | `#ECE0C7` | 236-224-199 | cards, soft backgrounds, text on turquoise |
| Secondary | Sand | `#AA8C6D` | 170-140-109 | lines, earth/ground in diagrams |
| Secondary | Yellow | `#F0BA4F` | 240-186-69 | "CASE DESIGN / OUR CALCULATION" tags, warnings, accents |
| Secondary | Blue | `#71B8D4` | 113-184-212 | water, cold, secondary chart series |
| Secondary | Gray | `#ADACAD` | 173-172-173 | axes, neutral lines |
| Web feedback | Error / alert | `#DE5E5E` | 222-94-94 | **only** for leaks, alarms, faults |
| Web feedback | Success | `#2AA880` | | |
| Web feedback | Warning | `#F2C56C` | | |
| Text | Ink (deck) | `#1E2A2B` | | body text on white/beige |
| Card tint (deck) | Soft beige | `#F6F1E6` | | content cards |

Primary colours must dominate; secondary colours support. White or turquoise slide backgrounds; beige for
"stage" slides (e.g., the demo slide). No gradients.

## 2. Typography

| Level | Font | Weight | Deck size |
|---|---|---|---|
| Title / display | **KFUPM Display** (family name in PowerPoint: `KFUPM`, `KFUPM Black`) | Bold / Black | 32 pt slide titles, 44 pt title slide |
| Section heading | KFUPM | Bold | 20 pt |
| Card heading | IBM Plex Sans Arabic SemiBold | — | 16–17 pt |
| Body | **IBM Plex Sans Arabic** | Regular | 13–15 pt |
| Caption / source | IBM Plex Sans Arabic | Regular | 10–12 pt |
| Kicker (small caps line above titles) | IBM Plex Sans Arabic SemiBold | letter-spacing +150 | 12 pt, Green |

Fallback font (only if the primary fonts are unavailable): **Segoe UI**. Font files: `assets/fonts/`
(KFUPM Display = `KFUPM-*.otf`; IBM Plex Sans Arabic `.ttf`, SIL Open Font License). **Always embed fonts in the
delivered .pptx** (see `06-deck-build.md`).

## 3. Logo

- Versions: **primary** (turquoise, for white/light backgrounds) `logo_primary.png`; **negative** (white, for
  turquoise/dark backgrounds or dark photos) `logo_negative.png`.
- Structure: tower icon + wordmark; the wordmark has a **5° slant** (the source of the brand's 5° motif).
- **Clear space** = 1X on all sides (X = icon height). Nothing may enter it.
- Don't: stretch, recolour, rotate, add effects, place on busy photos without contrast, redraw.
- Deck placement used: bottom-right of every slide (1.6" wide), top-left of the title slide (2.3" wide).

## 4. Brand graphic elements

- **FAST Container**: a parallelogram skewed **5°** that frames a photo or a title. In PowerPoint: a
  `parallelogram` shape with `adj = h·tan5°/min(w,h)`, or crop pictures into a parallelogram geometry.
  Use for hero photos, tags ("REAL · CITED"), buttons ("▶ Open the live demo"), takeaway boxes.
- **FAST Matrix**: generative pattern of vertical bars on a grid of squares skewed 5°, in Bold / Medium / Light
  units. Rules: use sparingly (title + closing slide only), **one matrix pattern per document**, never flip or
  rotate, never change the skew, no gradients, only approved colour combos (Green on Turquoise; Beige on
  Turquoise; Turquoise on Beige). The official generator is internal to KFUPM; `assets/brand/matrix_*.png`
  are approximations that follow the rules.
- **Iconography**: simple, modern line icons; construction inspired by the **octagon** of the logo icon. In decks:
  white line icons inside a turquoise **octagon badge** (`octagon` shape, `adj ≈ 0.2929`), or turquoise line icons
  on light backgrounds. 34 ready icons in `assets/brand/icons/` (`<name>_turq.png`, `_white.png`, `_green.png`):
  ruler, diameter, drop, route, gauge, eyeoff, warning, flask, approved, pipe, pin, target, waves, thermo, laser,
  pulse, amp, circulator, photodiode, adc, chip, bell, server, lossdown, funnel, truck, scissors, price, search,
  chart, fiber, shield, dashboard, coins. New icons: draw in the same style (48 px grid, 2.6 px stroke, round caps) —
  see `templates/deck/make_icons.py`.
- **Photography**: authentic, natural light, forward momentum; cut-outs or full-bleed; no heavy filters. The
  matrix may overlap photos partially, never fully.

## 5. Voice (for slide text and narration)

Forward-thinking, dynamic, collaborative, respectful. Clear and confident, no hype, no over-promising.
"Dream Big & Accomplish" is the brand line (don't put it on course slides unless asked).

## 6. Slide recipes that passed review (from the worked example)

- **Content slide frame**: kicker (Green, caps) at 0.42", title (KFUPM 32 pt Turquoise) at 0.7", footer
  "NN  EE 420 · <topic> · <name>" bottom-left 10 pt, logo bottom-right. Margins 0.6".
- **Dark slides** (title, closing): Turquoise background, white text, Beige secondary text, negative logo, green matrix.
- **Stat callout**: octagon icon badge + big number (KFUPM 28–36 pt) + 13 pt label.
- **Cards**: rounded rectangle, Soft beige `#F6F1E6`, icon badge + 16 pt SemiBold heading.
- **Tags**: 5° parallelogram, 11 pt SemiBold: `REAL · CITED` (Green/white), `CASE DESIGN` / `COURSE CHECK ·
  OUR CALCULATION` (Yellow/ink), `LAB` (Blue/white).
- **Key-terms strip**: light card `#EEF5F5` at the bottom of technical slides, search icon + "Key terms", 2 rows ×
  3 columns of "**Term:** short definition" at 10.5 pt.
- **Avoid**: accent lines under titles, full-width colour bars, edge stripes on cards, cream page backgrounds,
  more than one matrix, centred body text.
