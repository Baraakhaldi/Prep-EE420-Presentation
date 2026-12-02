# Slide 5 · How TTRA was deployed — narration script

Voice: ElevenLabs "George" (`eleven_v4`), per `Videos/_shared/VOICE.md`. Numbers marked *our calculation* come from `Deck/_build/slides_ttra.py`; everything else about TTRA is from the AP Sensing case study (2023).

Intro card (3 s): KFUPM logo + "EE 420 · Slide 5 · How TTRA was deployed". Outro (2 s): logo.

## 01 · Two halves: real deployment, and a course check  (20 s)

**On screen:** Full slide 5. The green 'REAL · FROM THE CASE STUDY' half is highlighted, then the yellow 'COURSE CHECK · OUR CALCULATION' half.

**Narration:**

Slide 5 answers two questions. How was the TTRA monitoring system really built? And can one formula from our course explain why it works? The left half is real, taken from the AP Sensing case study. The right half, in yellow, is our own calculation.

## 02 · The route, four substations, six DAS units  (35 s)

**On screen:** Zoom on the route diagram. The line draws from Taif to Abu Raka (new 40-inch section, green) and on to Al Baha (existing line). Substations S1–S4 drop in. Six DAS unit icons (N5200A, 50/70 km) appear, with a 'split per substation: not published' label.

**Narration:**

The water line runs about 210 km. A new 40-inch section goes from Taif to Abu Raka, and it joins the existing line that continues to Al Baha. Along the route there are four substations. Inside them, in standard 19-inch cabinets, sit six single-channel AP Sensing N5200A DAS units, with measuring ranges of 50 and 70 km. How the six units are split between the four substations is not published, so the slide does not guess, and neither will we.

## 03 · One 72-fiber cable, duct at 2 o'clock  (34 s)

**On screen:** Pipe cross-section as a clock face: the duct sits at 2 o'clock, 15–30 cm from the pipe wall. The cable opens into 72 fibers; one fiber per DAS unit lights up. Then the slide's trench picture, labelled 'AI illustration'.

**Narration:**

Beside the pipe runs one cable, the yellow line on the slide: a non-metallic cable with 72 fibers. Each DAS unit uses just one single-mode fiber of it. The cable is pulled through a duct at the 2 o'clock position, 15 to 30 cm from the pipe wall. That is close enough to feel the ground shake when someone digs nearby, and to pick up the signals of a leak. One honest note: the trench picture on this slide is an AI illustration, not a photo from the site.

## 04 · From the fiber to SCADA  (22 s)

**On screen:** Flow diagram: DAS units → 2 servers running SmartVision → owner's SCADA via Modbus TCP/IP. An alarm card shows type · time · location; a headphone icon: the operator can listen to the fiber.

**Narration:**

In the control centre, two servers run AP Sensing's SmartVision software. It draws the waterfall, and when the classifier raises an alarm, with its type, time and location, the alarm goes to the owner's SCADA system over Modbus TCP/IP. An operator can even click the alarm and listen to the fiber at that spot.

## 05 · Course check: why the unit must wait  (23 s)

**On screen:** Zoom on the yellow tag. A fiber of length L: a pulse runs to the far end and the echo returns. A timeline shows pulse 2 sent too early: two echoes overlap (red, ambiguous). Sent after T: clean. T = 2nL/c.

**Narration:**

Now the course check. A DAS unit cannot fire its next pulse until the echo from the far end of the fiber has come back. If it fired earlier, echoes from two pulses would arrive at the same moment, and we could no longer tell which metre each one came from. So the waiting time is the round-trip time: T = 2nL / c.

## 06 · 70 km: T ≈ 685 µs, pulse rate ≤ 1.46 kHz  (29 s)

**On screen:** The numbers write out: T = 2 × 1.468 × 70,000 m / 3×10⁸ m/s ≈ 685 µs; pulse rate ≤ 1/T ≈ 1.46 kHz; each metre sampled ≈ 1460 times per second.

**Narration:**

For a 70 km unit: T = 2 × 1.468 × 70,000 m ÷ 3×10⁸ m/s ≈ 685 µs. So the pulse rate can be at most 1/T ≈ 1.46 kHz. Every metre of fiber is therefore sampled about 1460 times per second. That is the sampling rate of our 'microphone'.

## 07 · Nyquist: highest sound ≈ 1/(2T)  (49 s)

**On screen:** A sine wave sampled at f_s: below f_s/2 the samples follow it; above f_s/2 they trace a false slow wave (aliasing). Then the slide's chart: the curve f_max = c/(4nL) draws, with dots at 50 km (1.02 kHz) and 70 km (0.73 kHz).

**Narration:**

And sampling has a limit we know from signals and systems: Nyquist. A signal sampled at f_s can only be recovered up to f_s over 2. Above that, the samples trace a false, slower wave: aliasing. So the highest sound frequency is 1/(2T) ≈ 0.73 kHz for 70 km. For a 50 km unit, T ≈ 490 µs, and the limit rises to ≈ 1.02 kHz. Put together: f_max = c / 4nL. Halve the fiber and you double the bandwidth. That is the curve on the slide. It is a real design trade-off: longer channels need fewer units, but hear lower frequencies.

## 08 · Why digging fits, and why leaks need temperature  (36 s)

**On screen:** On the chart, the band below 0.73 kHz is shaded. 'Digging: large, low-frequency' sits inside the band (check). 'Leak: high-frequency, weaker' reaches above it. A thermometer adds 'temperature change (DTGS)' → leak confirmed. Then the slide's 'Why it fits' card.

**Narration:**

So why does it work? Digging, jackhammers and heavy machines make large, low-frequency vibrations in the ground. They fall inside the band, and they are strong: a perfect match. A leak is different. The escaping water makes a weaker, higher-pitched signal, and much of it lies above what a long channel can hear. That is exactly why the case study does not rely on sound alone for leaks. Its classifier looks for a high-frequency signal together with a temperature change, measured on the same fiber by Distributed Temperature Gradient Sensing.

## 09 · Summary  (24 s)

**On screen:** Full slide 5, the key items highlighted one by one.

**Narration:**

To sum up: six units in four substations, one fiber each in a 72-fiber cable at 2 o'clock, and alarms to SCADA. And one line of course physics, T = 2nL over c, explains why longer channels hear lower frequencies, why digging is easy to catch, and why leaks need a second witness: temperature.
