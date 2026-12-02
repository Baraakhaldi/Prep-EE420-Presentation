# Live demo (Phase 6)

One self-contained HTML page that shows the physics happening, opened from the demo slide. In the worked
example (`examples/leak-detection-ttra/demo/3d_trench.html`) the class remembered the demo more than any slide.

## Design that worked
- **Left: the "real world" in 3D** (Three.js): the asset (pipe, cable, structure), with x-ray soil/materials so
  hidden parts stay visible, camera presets, drag-to-rotate, scroll-to-zoom.
- **Right: what the instrument/control room sees**, in 3–4 cards: the raw measurement (e.g., DAS waterfall:
  distance × time, colour = vibration), a second sensor (temperature trace), "what the software decides"
  (classifier bars), and "alarms sent to the control room" (log with time + km).
- **Two events, not more** (more confused the audience; a third "vehicle" event was removed). Each event tells a
  story with a start, a measurement signature and a decision (e.g., digging → rhythmic dots → intrusion alarm;
  leak → steady line + cooling → leak alarm).
- **"What is happening" card** on the 3D view: numbered steps that tick as the event progresses (driven by real
  state, not timers). Idle state explains the scene.
- **3D labels** anchored to objects ("Fiber feels it here · km 37.42", "Bucket strike → shock wave"), shown only
  when relevant and when the camera is close enough; check anchors are actually in front of the camera in each
  preset view.
- **Hide/Show labels button** at the **bottom right** (reachable while presenting) + `H` key.
- **Alarm banner** top-right (stays visible even with labels hidden).
- Big footer buttons with keys: event buttons, `View: … (1/2/3)`, `Reset (R)`; a small "simulation · not real data" note.
- **Still modes**: `#still` / `#<event>still` hash runs the simulation fast with rendering skipped, then draws one
  frame — used to make the slide image with headless Chrome.

## Offline rules (hard rule 11)
- `lib/three.min.js`: the classic UMD build (`three.min.js` r158 from cdnjs is the last convenient one; also in
  `assets/three.min.js`). ES modules don't load from `file://`.
- Fonts: `templates/demo/make_fonts_css.py` writes `assets/fonts.css` with KFUPM + Plex as base64 data URIs
  (file:// blocks `@font-face` URLs → fallback fonts otherwise).
- Only relative paths; logo in `assets/`.

## Build steps
1. Start from `templates/demo/demo_shell.html` (layout, camera, labels, story card, labels toggle, keys, log,
   still mode). Replace the scene objects and the two events with the topic's physics.
2. Make the measurement data honest to the physics (bins of the right size, signal shapes that match how the real
   instrument shows them, numbers that match the slides).
3. The classifier must decide from the **measurement data only** (not from the event flags), so the demo shows the
   real logic.
4. Test: serve the folder (`python -m http.server`) and open it in the browser pane, or run headless Chrome on
   the still modes; read console errors; step the simulation in JS (`frame(last + 33.3)` loops) to check
   decisions and timings; check each camera preset with and without labels.
5. Render `#still` at 1920×1080 → `Deck/assets/demo_still.png` → rebuild the demo slide.

## Presenting
Explain the screen in one breath ("left is underground, right is all the control room gets from the fiber"),
press one event, point at the measurement, wait for the decision, press the second event, reset, return to the
slides. Say "this is my simulation following the real layout".
