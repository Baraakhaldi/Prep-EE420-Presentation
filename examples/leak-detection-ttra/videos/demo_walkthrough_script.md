# Live demo — full walkthrough

A screen-recorded tour of the live demo (Demos/3d_trench.html): every part of the screen, then digging step by step, a reset, the leak step by step, and why the shape in distance and time tells the two events apart.

Length 6:12.6 · 1920×1080, 30 fps · voice: shared narrator (see `Videos/_shared/VOICE.md`) · subtitles burned in + `.srt`.

**Accuracy:** the demo is a simulation built for EE 420 that follows the TTRA layout (40-inch pipe, fiber duct at 2 o'clock). Nothing in it is measured data; the narration says so at the start and the end.

Picture: real frames of `Demos/3d_trench.html` recorded in headless Chromium, advanced exactly one frame at a time (slow motion and pauses are labelled on screen), with yellow highlight boxes/arrows added on top.

## 0:00 · Intro card (3 s)
KFUPM logo · EE 420 · SLIDE 7 · LIVE DEMO · Live demo walkthrough · Every part of the screen, then digging and a leak, step by step

## 0:03.0 · w01_intro

**Narration:** This is the live demo from slide 7. It is a simulation I built for this talk. It follows the layout of the real TTRA line, but the data is simulated, not measured, as the note at the bottom right says.

**On screen:** Highlight `footer .fine` at “as the note” — label “Simulation · not real data”.

## 0:17.0 · w02_halves

**Narration:** The left half shows what happens underground. The right half shows what the control room learns from the fiber.

**On screen:** Highlight `#view` 0.2 s in → at “The right half” — label “Underground (3D view)”; Highlight `aside` at “The right half” — label “What the fiber tells the control room”.

## 0:24.7 · w03_pipe

**Narration:** The big blue tube is the 40-inch water pipe. It is buried under about 1 metre of soil, as this label shows.

**On screen:** Highlight arrow to 3D point [0.0, -1.0, 2.0] 0.3 s in → at “It is buried” — label “40-inch water pipe”; Highlight the demo's own label 'soil cover…' at “It is buried”.

## 0:33.3 · w04_fiber

**Narration:** The thin orange line at 2 o'clock is the fiber cable in its duct, 15 to 30 cm from the pipe, as on the TTRA line. The demo splits it into 10-metre pieces, and a piece glows when it feels vibration. 10 metres is roughly the resolution of our calculation for a 100-nanosecond pulse.

**On screen:** Highlight arrow to 3D point [0.63, -1.14, 5.0] 0.3 s in — label “Fiber cable in its duct · 2 o'clock”.

## 0:55.2 · w05_xray

**Narration:** View 2 is the overview. The soil is drawn see-through, like an x-ray, so the buried pipe stays visible. Drag to rotate, scroll to zoom, and the buttons 1, 2 and 3 jump to the pipe, the overview and the excavator.

**On screen:** Demo presses **2** (view: overview) 0 s in; Highlight `#hint` at “Drag to rotate” → at “and the buttons”; Highlight `#btn1` + `#btn2` + `#btn3` at “and the buttons” — label “Camera views 1 · 2 · 3”.

## 1:12.5 · w06_story

**Narration:** Back to view 1. The dark card at the top left is the story card: it explains each step as it happens. A yellow number is the current step, and a green tick means done.

**On screen:** Demo presses **1** (view: pipe) 0 s in; Highlight `#story` at “The dark card” — label “Story card”.

## 1:26.0 · w07_waterfall

**Narration:** On the right, at the top, is the DAS waterfall: a picture of what the fiber feels.

**On screen:** Highlight `#wfCard` 0.2 s in — label “DAS waterfall”.

## 1:33.3 · w08_wf_x

**Narration:** Across is distance along the pipe: 1 kilometre, from km 36.9 to 37.9, in 100 columns of 10 metres each.

**On screen:** Highlight `#wfAxisX` + `#wfXt` 0.2 s in → at “in one hundred” — label “Distance along the pipe (km)”; Highlight waterfall column 50 (km 37.41) at “in one hundred” — label “1 column = 10 m”.

## 1:44.9 · w09_wf_y

**Narration:** Down is time: the newest row is at the top, and the picture holds the last 15 seconds.

**On screen:** Highlight `#wfAxisY` 0.2 s in — label “Time: now at the top”.

## 1:52.8 · w10_wf_color

**Narration:** Colour is vibration strength: dark teal is quiet, while green, yellow and white are stronger and stronger. Right now there is only faint background noise, the same everywhere.

**On screen:** Highlight `#wf` 0.2 s in — label “Brightness = vibration strength”; Highlight colour legend 0.6 s in.

## 2:06.1 · w11_temp

**Narration:** Below is the soil temperature along the same stretch: about 35 degrees everywhere. The real system also used temperature change to find leaks, and here a leak will show as a dip.

**On screen:** Highlight `#dts` 0.2 s in — label “Soil temperature along the fiber”.

## 2:19.8 · w12_decide

**Narration:** Next is what the software decides: a digging score and a leak score. Each bar fills as the evidence grows, and its tag changes from quiet to an alarm. The software reads only the fiber data, never the 3D picture.

**On screen:** Highlight 'What the software decides' card 0.2 s in → at “and its tag” — label “What the software decides”; Highlight `#cDig` + `#cLeak` at “and its tag” → at “The software reads” — label “Tags: quiet → alarm”; Highlight 'What the software decides' card at “The software reads” — label “Uses only fiber data”.

## 2:36.4 · w13_log

**Narration:** At the bottom is the alarm log: the messages sent to the control room, newest on top, each with its time.

**On screen:** Highlight alarm log 0.2 s in — label “Alarm log”.

## 2:44.5 · w14_dig_start

**Narration:** Now the first event: digging. View 3 shows where an excavator will work, about 2.5 metres from the pipe, near km 37.37. I press E.

**On screen:** Demo presses **3** (view: excavator) at “View three”; Demo presses **E** (digging) after “I press E”; Demo zoomed out 3 scroll steps after “I press E”; Highlight `#btnE` after “I press E” — label “E = digging”.

## 2:57.9 · w15_strikes

**Narration:** Each time the bucket hits the ground, a red ring spreads out: the shock wave in the soil. The nearest 10 metres of fiber glows, and the waterfall gets a bright dot in one column, at km 37.37. The bucket hits twice per scoop, so the dots come in pairs.

**On screen:** Demo runs ×0.25 speed until demo clock 1.08 s after the key press; Demo runs paused until at “The bucket hits”; Demo runs ×0.25 speed until demo clock 1.85 s after the key press; Demo runs paused; Highlight arrow to 3D point [-3.3, 0.1, -60] at “a red ring” → at “The nearest” — label “Shock wave”; Highlight arrow to 3D point [0.63, -1.14, -55] at “The nearest” → at “and the waterfall” — label “This 10 m of fiber glows”; Highlight waterfall column 46 (km 37.37) at “and the waterfall” — label “km 37.37”.

## 3:17.5 · w16_dig_alarm

**Narration:** After two strong hits at one spot within a few seconds, the software sees the digging pattern: short impacts, repeating at one place. The digging tag turns yellow, a DIGGING banner appears, and the log says a team was sent, before the bucket reaches the pipe.

**On screen:** Demo runs paused until at “The digging tag”; Demo runs ×0.4 speed until demo clock 2.6 s after the key press; Demo runs ×0.8 speed; Highlight `#cDig` at “The digging tag” → at “a DIGGING banner” — label “Digging → yellow”; Highlight `#banner` at “a DIGGING banner” → at “and the log”; Highlight alarm log at “and the log” — label “Team sent”.

## 3:35.5 · w17_dig_shape

**Narration:** Every scoop adds another pair of dots in the same column: a dotted vertical line. It is narrow in distance, because the source stays in one place, and broken in time, because the strikes are separate impacts.

**On screen:** Demo runs ×1.5 speed; Highlight waterfall column 46 (km 37.37) 0.3 s in — label “Digging: dotted line”.

## 3:50.3 · w18_reset

**Narration:** Press R to reset, and the screen clears.

**On screen:** Demo presses **R** (reset) after “Press R”; Highlight `#btnR` at “Press R” — label “R = reset”.

## 3:54.6 · w19_leak_start

**Narration:** Now the second event: a leak. I press L. A joint at km 37.42 starts leaking at 4 o'clock, on the lower side of the pipe, and water sprays into the soil. The red shells show its hiss spreading through the ground.

**On screen:** Demo presses **L** (leak) after “I press L”; Demo runs real time until after “I press L”; Demo runs ×0.15 speed; Highlight `#btnL` after “I press L” → 4.5 s in — label “L = leak”.

## 4:12.4 · w20_leak_line

**Narration:** Unlike the bucket, the hiss never stops. So the fiber there feels it all the time, and the waterfall draws a steady bright line in one column.

**On screen:** Demo runs ×0.4 speed until demo clock 4.15 s after the key press; Demo runs paused; Highlight waterfall column 52 (km 37.42) at “and the waterfall” — label “km 37.42: steady line”.

## 4:22.9 · w21_possible

**Narration:** After a few seconds of steady sound, the software marks a possible leak. The leak tag turns yellow, and the log says it is checking the temperature.

**On screen:** Demo runs ×0.12 speed until demo clock 4.6 s after the key press; Demo runs paused; Highlight `#cLeak` at “The leak tag” → at “and the log” — label “possible leak”; Highlight alarm log at “and the log” — label “Checking temperature”.

## 4:33.0 · w22_why_wait

**Narration:** Why wait? A steady sound alone could also be a pump or an idling machine. So the software waits for a second, independent sign.

**On screen:** Demo runs paused.

## 4:43.1 · w23_cooling

**Narration:** That sign is temperature. Water soaking into the soil cools it. A blue zone grows around the leak, and the temperature line dips at the same kilometre.

**On screen:** Demo runs ×0.25 speed until demo clock 6.8 s after the key press; Demo runs paused; Highlight the demo's own label 'Wet soil cools…' at “A blue zone” → at “and the temperature”; Highlight temperature trace at column 52 at “and the temperature” — label “Dip at km 37.42”.

## 4:54.2 · w24_confirmed

**Narration:** When the dip passes 1 degree, sound and temperature agree, and the leak is confirmed. The tag turns red, and the banner shows LEAK at km 37.42, plus or minus 10 metres: one waterfall column. The alarm goes to SCADA, so the operators can isolate that section.

**On screen:** Demo runs ×0.12 speed until demo clock 7.05 s after the key press; Demo runs ×0.6 speed; Highlight `#cLeak` at “The tag turns red” → at “and the banner” — label “LEAK”; Highlight `#banner` at “and the banner” → at “The alarm goes”; Highlight alarm log at “The alarm goes” — label “Sent to SCADA”.

## 5:15.5 · w25_both

**Narration:** Finally, I press E again, so both events run together, and switch to the overview.

**On screen:** Demo presses **E** (digging) after “I press E again”; Demo presses **2** (view: overview) after “switch to the overview”.

## 5:22.3 · w26_shapes

**Narration:** On the waterfall the two events are only a few columns apart, but they look completely different. Digging is short bright dots in pairs: an impulsive source. The leak is one unbroken line: a steady source, and only the leak cools the soil. Shape in distance and time, plus temperature, is what tells events apart, not loudness alone.

**On screen:** Highlight waterfall column 46 (km 37.37) at “Digging is short” — label “Digging: dots”; Highlight waterfall column 52 (km 37.42) at “The leak is one” — label “Leak: steady line”; Highlight temperature trace at column 52 at “and only the leak” → at “Shape in distance” — label “Only the leak cools”.

## 5:47.1 · w27_close

**Narration:** To sum up: this is a simulation that follows the TTRA layout, not real data. It uses the same two ideas as the real system: intrusion is a large, low-frequency vibration at one place, and a leak is a steady, high-frequency signal plus a temperature change. Press R to reset, and you are ready to present.

**On screen:** Demo presses **R** (reset) after “Press R”; Highlight `footer .fine` 0.3 s in → at “It uses” — label “Simulation · not real data”.

## 6:10.6 · Outro (2 s)
KFUPM logo.
