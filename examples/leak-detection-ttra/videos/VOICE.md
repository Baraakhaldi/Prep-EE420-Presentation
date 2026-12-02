# Voice for every video (use exactly this)

Use the shared helper `Videos/_shared/narrate.py` for all narration and subtitles. Don't write your own TTS client,
and never open or print `Project Presentation/.env`.

## Engines
1. **ElevenLabs (primary)** — voice **George** (`JBFqnCBsd6RMkjVDRZzb`), model `eleven_v4`, stability 0.55,
   similarity 0.75, text normalization on. Subtitles: ElevenLabs speech-to-text `scribe_v3` (word timings).
2. **Fallback (when ElevenLabs is out of credits)** — Microsoft neural voice **en-GB-RyanNeural** (edge-tts, free).
   The helper switches automatically: on an out-of-credits error it writes `Videos/_shared/ELEVENLABS_EXHAUSTED`,
   and from then on `narrate.py engine` returns `fallback` for every session.

## Rule: one voice per video
1. Before narrating a video: `python Videos/_shared/narrate.py engine` → use that value for **all** its scenes:
   `python Videos/_shared/narrate.py tts --text-file s01.txt --out s01.mp3 --engine <value> [--prev-file s00.txt --next-file s02.txt]`
2. If a call exits with code 3 / `OUT_OF_CREDITS` part-way through, **regenerate every scene of that video** with
   `--engine fallback` (never mix George and Ryan in one video).
3. Subtitles from the final narration:
   - ElevenLabs engine: `python Videos/_shared/narrate.py srt --audio narration.mp3 --out video.srt`
   - Either engine (no credits needed): `python Videos/_shared/narrate.py srt --from-scenes s01.mp3 s02.mp3 ... --out video.srt [--gap <seconds of silence you add between scenes>]`
     (each `tts` call writes `<scene>.mp3.srt` next to the audio).
4. Report in your final message which engine each video used.

## Writing tips
Write numbers and formulas as spoken words ("z equals c t over two n", "minus seventy-two d B m"); keep narration
tight (every character uses ElevenLabs credits); pass neighbouring scenes with `--prev-file/--next-file`.
