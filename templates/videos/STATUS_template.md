# Video status board (kept by the watcher session)

Last update: <YYYY-MM-DD HH:MM> (UTC+3)

Stages: script → visuals → narration → rendered → checked (watcher QA passed).
Engine check: ElevenLabs audio is 44.1 kHz, edge-tts 24 kHz, SAPI 22.05 kHz (ffprobe the narration file).

| # | Video folder | Owner session | Stage | Engine | Duration | Issues / notes |
|---|---|---|---|---|---|---|
| 1 | `slide_01_<name>` | <session name> | script | | | |
| 2 | `slide_02_<name>` | | | | | |

## QA checklist (per finished video)
- [ ] 1920×1080, 30 fps, AAC audio track, duration in range
- [ ] `script.md`, `.mp4`, `.srt` all present in the video's folder
- [ ] Sampled frames: intro card, slide zooms, no text overlapping logo/subtitles, brand colours/fonts
- [ ] Subtitles in sync (first speech time vs first cue)
- [ ] Facts spot-check against BRIEF.md: "our calculation" and "simulation" said where needed; nothing from "never claim"
- [ ] One voice for the whole video

## ElevenLabs credits
<used / total, and when the marker appeared, if ever>

## Log
- <HH:MM> Watcher started; subscribed to all sessions.
