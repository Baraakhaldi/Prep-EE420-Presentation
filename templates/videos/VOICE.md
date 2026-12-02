# Voice for every video (use exactly this)

<!-- Claude: keep only the engines the student chose in Round 6, then copy to <project>/Videos/_shared/VOICE.md
     BEFORE starting any video session. If you change it later, message every session and list the videos to redo. -->

Use the shared helper `Videos/_shared/narrate.py` for all narration and subtitles. Don't write your own TTS client,
and never open, print or copy `<project>/.env`.

## Engines
1. **Primary: <ElevenLabs | edge | sapi>**
   - ElevenLabs: voice **George** (`JBFqnCBsd6RMkjVDRZzb`), model `eleven_v4`, stability 0.55, similarity 0.75.
     Subtitles via ElevenLabs speech-to-text `scribe_v3` (word timings).
   - edge: Microsoft neural voice **en-GB-RyanNeural** (free, needs internet).
   - sapi: offline Windows voice (free, basic).
2. **Fallback (when ElevenLabs is out of credits): edge, en-GB-RyanNeural.** The helper switches automatically: it
   writes `Videos/_shared/ELEVENLABS_EXHAUSTED` and from then on `narrate.py engine` returns `edge` for every session.

## Rule: one voice per video
1. Before narrating a video: `python Videos/_shared/narrate.py engine` → use that value for **all** its scenes:
   `python Videos/_shared/narrate.py tts --text-file s01.txt --out s01.mp3 --engine <value> [--prev-file s00.txt --next-file s02.txt]`
2. If a call exits with code 3 / `OUT_OF_CREDITS` part-way, **regenerate every scene of that video** with
   `--engine edge` (never mix voices in one video).
3. Subtitles from the final narration:
   - ElevenLabs: `python Videos/_shared/narrate.py srt --audio narration.mp3 --out video.srt`
   - Any engine: `python Videos/_shared/narrate.py srt --from-scenes s01.mp3 s02.mp3 ... --out video.srt [--gap <s>]`
4. Say in your final report which engine each video used.

## Credit plan
<e.g. "Talk slides use ElevenLabs; hidden backup videos use edge from the start to save credits.">

## Writing tips
Write numbers and formulas as spoken words ("z equals c t over two n", "minus seventy-two d B m"); short sentences;
say "our calculation" and "simulation" where they apply; keep narration tight (every character costs credits).
Put project names and acronyms one per line in `Videos/_shared/keyterms.txt` so subtitles spell them right.
