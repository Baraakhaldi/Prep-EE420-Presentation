# Slide 7 · Live demo — guide for presenting it

A short guide to slide 7: what is on the slide, and exactly what to press and say when you open the live demo (Demos/3d_trench.html) during the talk.

Length 1:57.7 · 1920×1080, 30 fps · voice: shared narrator (see `Videos/_shared/VOICE.md`) · subtitles burned in + `.srt`.

**Accuracy:** the demo is a simulation built for EE 420 that follows the TTRA layout (40-inch pipe, fiber duct at 2 o'clock). Nothing in it is measured data; the narration says so at the start and the end.

Picture: real frames of `Demos/3d_trench.html` recorded in headless Chromium, advanced exactly one frame at a time (slow motion and pauses are labelled on screen), with yellow highlight boxes/arrows added on top.

## 0:00 · Intro card (3 s)
KFUPM logo · EE 420 · SLIDE 7 · LIVE DEMO · From a bucket strike to an alarm · What is on slide 7, and what to do when you present it

## 0:03.0 · s01_slide

**Narration:** Slide 7 is the live demo: from a bucket strike to an alarm. On the left is a still picture of the demo. Under it is the most important line: this is a simulation built for this talk, following the TTRA layout, not real data. Say that out loud.

**On screen:** Slide 7 (re-created from the current deck source); Highlight `#still` at “On the left” → at “Under it”; Highlight `#simnote` at “Under it” — label “Say it: simulation, not real data”.

## 0:22.4 · s02_steps

**Narration:** On the right are the three things you will do. Press E for digging. Press L for a leak. And read the story card, which explains each step as it happens. The green button opens the demo in the browser, and it works offline.

**On screen:** Slide 7 (re-created from the current deck source); Highlight `#stepE` + `#stE` + `#sdE` at “Press E for” → at “Press L for”; Highlight `#stepL` + `#stL` + `#sdL` at “Press L for” → at “And read”; Highlight `#stepi` + `#sti` + `#sdi` at “And read” → at “The green button”; Highlight `#btn` + `#btncap` at “The green button” — label “Click to open”.

## 0:38.9 · s03_open

**Narration:** Click the button. Start with one sentence about the screen: the blue pipe, and the orange fiber at 2 o'clock. The left is underground; the right is what the control room learns from the fiber.

**On screen:** Highlight arrow to 3D point [0.0, -1.0, 2.0] at “the blue pipe” → at “and the orange” — label “Blue pipe”; Highlight arrow to 3D point [0.63, -1.14, 5.0] at “and the orange” → at “The left is” — label “Orange fiber · 2 o'clock”; Highlight `#view` at “The left is” → at “the right is” — label “Underground”; Highlight `aside` at “the right is” — label “What the control room learns”.

## 0:53.1 · s04_press_e

**Narration:** Press E. An excavator digs. Within about 2 seconds, each bucket strike has made a bright dot at one spot on the waterfall, and the yellow DIGGING alarm is up. Say: like the real tests, each strike is one bright dot at one place.

**On screen:** Demo presses **E** (digging) after “Press E”; Demo runs real time until after “Press E”; Demo runs ×0.25 speed until after “is up.”; Demo runs real time; Highlight `#btnE` at “Press E” → 2.2 s in — label “E”; Highlight waterfall column 46 (km 37.37) at “a bright dot” → at “and the yellow” — label “Dots at km 37.37”; Highlight `#banner` at “and the yellow” → at “Say: like”.

## 1:11.5 · s05_press_l

**Narration:** Then press L, without resetting. Water sprays, and a steady bright line appears next to the dots. After about 5 seconds the log says possible leak. Two seconds later the soil has cooled, the temperature dips, and the red LEAK banner shows km 37.42. Say: sound and temperature agree.

**On screen:** Demo presses **L** (leak) after “press L”; Demo runs real time until after “press L”; Demo runs ×0.45 speed until after “agree.”; Demo runs real time; Highlight `#btnL` at “press L” → 2.5 s in — label “L”; Highlight waterfall column 52 (km 37.42) at “a steady bright” → at “After about” — label “Steady line”; Highlight alarm log at “After about” → at “Two seconds” — label “possible leak”; Highlight temperature trace at column 52 at “the temperature dips” → at “and the red” — label “Dip”; Highlight `#banner` at “and the red” → at “Say: sound”.

## 1:36.6 · s06_tips

**Narration:** A few tips. Let each alarm appear before you talk over it. If the camera ends up somewhere odd, press 1, 2 or 3. If anything goes wrong, press R and start again. The whole demo takes about a minute and a quarter; then go back to the slides.

**On screen:** Highlight `#btn1` + `#btn2` + `#btn3` at “If the camera” → at “If anything” — label “Views 1 · 2 · 3”; Highlight `#btnR` at “If anything” → at “The whole demo” — label “R = reset”.

## 1:55.7 · Outro (2 s)
KFUPM logo.
