# Slide 6 · What the fiber saw on the TTRA line — explainer video script

Narration voice: ElevenLabs George (eleven_v4), via Videos/_shared/narrate.py. Total length: 6:24.

## 0:00 · Intro card

**On screen:** KFUPM logo · EE 420 · Slide 6 · What the fiber saw

## 0:03 · The slide at a glance

**On screen:** Slide 6 full screen; spotlight on the digging-test figure, the 'Detected and verified' card, then the real alarm screen.

**Narration:**

Slide six shows what the fiber actually saw on the TTRA line. Everything here is real, from AP Sensing's 2023 case study of the system. It has three parts: digging tests on the left, real detections at the top right, and a real alarm screen below. But first, let's learn to read those blue and red pictures. They are called waterfalls.

*Source:* AP Sensing TTRA case study (2023), Figures 1 and 2; slide 6 of the deck.

## 0:27 · How a waterfall is built

**On screen:** Animated diagram (illustration): DAS unit fires a pulse down the fiber, echoes return; z = c·t/2n; one pulse becomes one coloured row; rows stack downward; axes labelled distance → and time ↓.

**Narration:**

Here is how a waterfall is built. The interrogator fires a short laser pulse down the fiber, and listens to the Rayleigh echo from every point. An echo arriving after time t comes from a distance z equal to c t over two n, so every point gets its own position. So one pulse gives one row: distance across, vibration energy as colour, from quiet blue to loud red. The next pulse adds the next row just below it, many times a second. So in a waterfall, distance runs across, time runs down, and colour is vibration energy. A quiet fiber is a sea of blue.

## 1:08 · One bucket strike = one stripe

**On screen:** Animated diagram (illustration): an excavator strikes next to the buried fiber; waves reach the cable; a short horizontal bright stripe appears at that distance; repeated strikes build a ladder of stripes in one column ('WHERE' = column, 'WHEN' = each rung).

**Narration:**

Now put an excavator beside the cable. When the bucket hits the ground, a burst of vibration travels through the soil to the cable. It is brief, so it lights up only a few rows. But it spreads through the ground, so it lights up a stretch of cable, strongest at the closest point. That is one short, horizontal, bright stripe. The bucket strikes again: another stripe, at the same distance, a little later. Strike after strike, you get a ladder in one column. The column tells you where; each rung tells you when.

## 1:42 · The real digging tests (case study Fig. 1)

**On screen:** Case study Figure 1 (real): four photo/waterfall pairs. Tag '12 sites tested · 4 shown'; photo and waterfall of pair 1 outlined; axes 'distance →' and 'time ↓' added on the waterfall.

**Narration:**

Now the real data. To set up the alarms, the team ran machinery digging tests at twelve locations along the route. The case study shows four of them. In each pair, the left photo is the site before digging, and the right is its waterfall while digging. The figure has no axis labels, so we read it the way the slide does: distance across, time down.

*Source:* AP Sensing case study, Figure 1 and Results section (twelve locations).

## 2:05 · Pair 1

**On screen:** Zoom on pair 1 (real): photo labelled; waterfall's central band outlined; arrows to red rungs ('one rung = one bucket strike'); wide green halo marked.

**Narration:**

Pair one: a site beside a road. In the waterfall, a bright vertical band sits in the middle, and inside it a ladder of red and yellow rungs. Each rung is one bucket strike, all at the same place on the fiber. Here the energy spreads wide, with green halos reaching far to both sides.

*Source:* AP Sensing case study, Figure 1 (top-left pair). Descriptions are our reading of the image.

## 2:26 · Pair 2

**On screen:** Zoom on pair 2 (real): narrow column of tight knots outlined; two isolated blips on the right ringed.

**Narration:**

Pair two: rocky, open ground near a building. This column is narrower, and the strikes are tight, separate knots. The two small blips on the right are short events somewhere else. A single blip is not a pattern; a repeated ladder at one spot is. That is what a classifier learns to tell apart.

*Source:* AP Sensing case study, Figure 1 (top-right pair). Descriptions are our reading of the image.

## 2:48 · Pair 3

**On screen:** Zoom on pair 3 (real): central ladder outlined; separate green patch on the left ringed.

**Narration:**

Pair three: sandy ground, with the test team standing nearby. Again a clear ladder in one column, plus a separate green patch on the left, at a different place and a different time.

*Source:* AP Sensing case study, Figure 1 (bottom-left pair). Descriptions are our reading of the image.

## 3:00 · Pair 4

**On screen:** Zoom on pair 4 (real): wide, diffuse green band outlined; label 'same digging, different imprint'.

**Narration:**

Pair four looks different again. The band is wider and more diffuse, mostly green, with only a few sharp red peaks. Same kind of machine, same kind of digging, but a very different imprint.

*Source:* AP Sensing case study, Figure 1 (bottom-right pair). Descriptions are our reading of the image.

## 3:14 · Why the four look different

**On screen:** Left: side view along the fiber, a strike at distance d above the cable, waves spreading, glow along the cable (near vs far). Right: illustrative energy-along-fiber curves (near = tall/narrow, far = low/wide; ~1/distance, our sketch). Then the real pair-2 and pair-4 waterfalls side by side.

**Narration:**

Why do they look so different? The case study names two causes: soil type, and distance to the cable. Distance first. The farther the bucket is from the cable, the more the wave spreads out and fades on the way. So the stripe is weaker. And because the wave fans out, it reaches a longer stretch of cable, so the stripe is also wider. Then soil. Rock, sand, loose fill and wet ground carry vibration differently. Some pass a sharp, strong knock; others smear it into a soft, wide glow.

*Source:* Case study, Results: 'Depending on the soil type and distance to the fiber optic cable … different magnitude and width'. The amplitude curves (~1/distance) are our illustration.

## 3:50 · Why twelve test sites

**On screen:** Twelve octagon badges (sites, illustrative order/soils). Bars: digging on hard ground, digging on soft ground, harmless vibration; a single threshold set high misses soft-ground digging, set low raises a false alarm; then 'classifier tuned on real strikes from 12 sites'. Note: no false-alarm number is published.

**Narration:**

That is why they tested twelve sites, not one. One threshold can't fit every soil. Set it high, and digging in soft ground is missed. Set it low, and harmless vibrations raise alarms. Real strikes recorded in many soils let the event classifier recognise digging with high confidence, while keeping false alarms low. The case study gives no number for the false alarm rate, so neither will we.

*Source:* Case study, Results: twelve locations, various ground types, classifier 'high confidence level while keeping a low False Alarm Rate'. The threshold bars are our illustration.

## 4:16 · Detected and verified

**On screen:** The slide's 'Detected and verified' card, each activity ringed in turn; side cards: TPI = large, low-frequency vibration; Leak = high-frequency signal + temperature change (DTGS).

**Narration:**

Did it work outside the tests? Yes. Since commissioning, real trenching, jackhammering, asphalt breaking and road construction near the pipeline were all detected and verified. All four are third-party intrusion: large, low-frequency vibration in the ground, exactly what intrusion detection looks for. Leaks are classified differently: a high-frequency signal plus a temperature change. More on that on slide eight.

*Source:* Case study, Conclusion (detections) and Solution (TPI = low-frequency; leaks = high-frequency + DTGS).

## 4:46 · The real alarm screen

**On screen:** Case study Figure 2 (real SmartVision screen, Abu Raka → Al Baha): zoom on the pipeline bar (Abu Raka, Al Baha, stations), the colour scale, the circled red activity, then the alarm pop-up with WHAT / WHEN / WHERE outlined; end with TYPE · TIME · LOCATION.

**Narration:**

Finally, what the operator sees: a real SmartVision screen for the existing line, from Abu Raka to Al Baha. The pipeline is drawn as a bar, Abu Raka on the left, Al Baha on the right, with the stations as triangles. Its colour is the live acoustic energy, read with the scale on the right. Near the Al Baha end, a red cluster is circled. That is the activity. The pop-up is the alarm. What: a DAS alarm, of type TPI, third-party intrusion. When: the start time and the duration. Where: the position along the pipeline in metres, the fiber position, and the zone between two manholes. Type, time and location: exactly what the case study says every alarm carries.

*Source:* Case study Figure 2 (bottom) and text: 'Alarm notifications include information on the type, time, and location'.

## 5:36 · Alarm to SCADA, and listening in

**On screen:** Chain diagram: DAS unit → SmartVision → owner's SCADA (Modbus TCP/IP) → operator; a return path 'click the alarm location → hear the live sound from that DAS unit'.

**Narration:**

SmartVision forwards the alarm to the owner's SCADA system over Modbus TCP/IP, into the control room that already runs the line. The operator can also click the alarm location, and listen to the live sound streamed from that DAS unit.

*Source:* Case study, Results: alarms forwarded to SCADA via Modbus TCP/IP; operator can click and listen to streamed audio.

## 5:52 · Recap

**On screen:** Four recap cards appear one per sentence.

**Narration:**

A waterfall shows distance across, time down, and vibration energy as colour. One stripe is one strike at one place; a ladder in one column means digging. Soil and distance change the stripe's width and strength, so twelve test sites were used to tune the classifier and keep false alarms low. And on the real line, trenching, jackhammering, asphalt breaking and road works became alarms, with type, time and location, sent to SCADA.

## 6:22 · Outro

**On screen:** KFUPM logo

