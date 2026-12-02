"""Shared narration helper for the explainer videos (one voice per video, same rules for every session).

Copy to <project>/Videos/_shared/narrate.py. Commands:
    python narrate.py engine                      -> prints the engine the next video will use
    python narrate.py tts --text-file scene01.txt --out scene01.mp3 [--prev-file s00.txt] [--next-file s02.txt]
                          [--engine auto|elevenlabs|edge|sapi]
    python narrate.py srt --audio narration.mp3 --out video.srt            (ElevenLabs speech-to-text, word timings)
    python narrate.py srt --from-scenes scene01.mp3 scene02.mp3 ... --out video.srt   (joins the per-scene .srt files)

Engines (choose in VOICE.md; Claude has no voice of its own)
- elevenlabs : best quality, uses credits. Key in <project>/.env as ELEVENLABS_API_KEY (created by
               `npx -y @elevenlabs/cli@latest onboard init`). Never print, copy or commit the key.
- edge       : free Microsoft neural voice via `pip install edge-tts` (needs internet). Word timings -> subtitles.
- sapi       : free, offline, basic Windows voice (System.Speech via PowerShell). Scene-level subtitles only.
`auto` = elevenlabs while the key exists and credits last, else edge. When ElevenLabs runs out, the marker file
ELEVENLABS_EXHAUSTED is written here so every session switches. A video must never mix voices: decide the engine once
per video (`narrate.py engine`), pass it with --engine, and if credits run out mid-video regenerate the whole video.
Every tts call also writes <out>.srt so `srt --from-scenes` works with any engine.
Project words for speech-to-text (names, acronyms) go one per line in keyterms.txt next to this script.
Override the .env location with the environment variable NARRATE_ENV.
"""
import argparse, asyncio, os, pathlib, sys, time

HERE = pathlib.Path(__file__).resolve().parent
ENV = pathlib.Path(os.environ.get("NARRATE_ENV") or HERE.parents[1] / ".env")   # <project>/.env
MARKER = HERE / "ELEVENLABS_EXHAUSTED"

VOICE_ID = "JBFqnCBsd6RMkjVDRZzb"                  # George: male, calm, narrative (ElevenLabs pre-made voice)
MODEL_ID = "eleven_v4"                             # check the current model list if this one is retired
STT_MODEL = "scribe_v3"
FALLBACK_VOICE = "en-GB-RyanNeural"                # edge-tts voice closest to George
SAPI_RATE = 0                                      # -10 (slow) .. 10 (fast)
_kt = HERE / "keyterms.txt"
KEYTERMS = [w.strip() for w in _kt.read_text(encoding="utf-8").splitlines() if w.strip()][:50] if _kt.exists()     else ["KFUPM", "EE 420", "OTDR", "EDFA", "APD", "dBm", "Rayleigh"]


class OutOfCredits(RuntimeError):
    pass


def load_env(path=ENV):
    if not path.exists():
        return
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            k, v = line.split("=", 1)
            os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))


_client = None
def client():
    global _client
    if _client is None:
        load_env()
        from elevenlabs import ElevenLabs
        _client = ElevenLabs()
    return _client


def engine():
    return "edge" if MARKER.exists() or not ENV.exists() else "elevenlabs"


def _is_quota(e):
    s = f"{getattr(e, 'status_code', '')} {getattr(e, 'body', '')} {e}".lower()
    return any(k in s for k in ("quota_exceeded", "quota exceeded", "insufficient", "paid_plan_required", "credits")) \
        or getattr(e, "status_code", None) == 402


def _ts(t):
    t = max(0.0, t); h, rem = divmod(t, 3600); m, s = divmod(rem, 60)
    return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{int(round((s - int(s)) * 1000)) % 1000:03d}"


def _cues_to_srt(cues):   # cues: list of (start, end, text)
    out = []
    for i, (a, b, t) in enumerate(cues, 1):
        out += [str(i), f"{_ts(a)} --> {_ts(b)}", t, ""]
    return "\n".join(out)


def _group(words, max_chars=42, max_dur=3.5):   # words: list of (start, end, text)
    cues, cur = [], []
    for w in words:
        if cur and (len(" ".join(x[2] for x in cur + [w])) > max_chars or w[1] - cur[0][0] > max_dur
                    or cur[-1][2].endswith((".", "?", "!"))):
            cues.append(cur); cur = []
        cur.append(w)
    if cur:
        cues.append(cur)
    return [(c[0][0], c[-1][1], " ".join(x[2] for x in c)) for c in cues]


def _el_tts(text, out, prev, nxt):
    from elevenlabs import VoiceSettings
    for attempt in range(4):
        try:
            resp = client().text_to_speech.convert_with_timestamps(
                text=text, voice_id=VOICE_ID, model_id=MODEL_ID,
                voice_settings=VoiceSettings(stability=0.55, similarity_boost=0.75),
                apply_text_normalization="on", output_format="mp3_44100_128", previous_text=prev, next_text=nxt)
            break
        except Exception as e:  # noqa: BLE001
            if _is_quota(e):
                MARKER.write_text(f"ElevenLabs out of credits at {time.ctime()}\n", encoding="utf-8")
                raise OutOfCredits(str(e)[:300]) from None
            if getattr(e, "status_code", None) == 429 and attempt < 3:
                time.sleep(5 * (attempt + 1)); continue
            raise
    import base64
    out.write_bytes(base64.b64decode(resp.audio_base_64))
    al = resp.normalized_alignment or resp.alignment
    words, cur, start = [], "", None
    for ch, a, b in zip(al.characters, al.character_start_times_seconds, al.character_end_times_seconds):
        if ch.isspace():
            if cur: words.append((start, last, cur)); cur = ""
        else:
            if not cur: start = a
            cur += ch; last = b
    if cur: words.append((start, last, cur))
    return words


def _fb_tts(text, out):
    import edge_tts
    words = []
    async def run():
        com = edge_tts.Communicate(text, FALLBACK_VOICE, rate="-4%", boundary="WordBoundary")
        with open(out, "wb") as f:
            async for chunk in com.stream():
                if chunk["type"] == "audio":
                    f.write(chunk["data"])
                elif chunk["type"] == "WordBoundary":
                    a = chunk["offset"] / 1e7; words.append((a, a + chunk["duration"] / 1e7, chunk["text"]))
    asyncio.run(run())
    return words


def _sapi_tts(text, out):
    """Offline Windows voice -> WAV, then mp3 via ffmpeg. One subtitle cue per sentence, timed by length."""
    import subprocess, tempfile, re as _re
    wav = pathlib.Path(tempfile.gettempdir()) / (out.stem + "_sapi.wav")
    txt = pathlib.Path(tempfile.gettempdir()) / (out.stem + "_sapi.txt"); txt.write_text(text, encoding="utf-8")
    ps = ("Add-Type -AssemblyName System.Speech; $s = New-Object System.Speech.Synthesis.SpeechSynthesizer; "
          f"$s.Rate = {SAPI_RATE}; $s.SetOutputToWaveFile('{wav}'); "
          f"$s.Speak([IO.File]::ReadAllText('{txt}')); $s.Dispose()")
    subprocess.run(["powershell", "-NoProfile", "-Command", ps], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(wav), "-b:a", "128k", str(out)], check=True)
    total = _duration(out); sents = [x for x in _re.split(r"(?<=[.!?])\s+", text.strip()) if x]
    n = sum(len(x) for x in sents) or 1; words, t = [], 0.0
    for x in sents:
        d = total * len(x) / n; words.append((t, t + d, x)); t += d
    return words


def tts(text, out, prev=None, nxt=None, eng="auto"):
    out = pathlib.Path(out); out.parent.mkdir(parents=True, exist_ok=True)
    use = engine() if eng == "auto" else eng
    if use == "elevenlabs":
        words = _el_tts(text, out, prev, nxt)
    elif use == "sapi":
        words = _sapi_tts(text, out)
    else:
        words = _fb_tts(text, out)
    cues = [(a, b, t) for a, b, t in words] if use == "sapi" else _group(words)
    out.with_suffix(out.suffix + ".srt").write_text(_cues_to_srt(cues), encoding="utf-8")
    return out, use


def _duration(path):
    import subprocess, json
    r = subprocess.run(["ffprobe", "-v", "quiet", "-print_format", "json", "-show_format", str(path)], capture_output=True, text=True)
    return float(json.loads(r.stdout)["format"]["duration"])


def srt_from_audio(audio, out):
    with open(audio, "rb") as f:
        result = client().speech_to_text.convert(file=f, model_id=STT_MODEL, timestamps_granularity="word",
                                                 tag_audio_events=False, keyterms=KEYTERMS)
    words = [(w.start, w.end, w.text) for w in result.words if w.type == "word"]
    pathlib.Path(out).write_text(_cues_to_srt(_group(words)), encoding="utf-8")


def srt_from_scenes(scenes, out, gap=0.0):
    """Join per-scene subtitles; scene k starts after the durations of scenes 0..k-1 (+ gap seconds each)."""
    import re
    cues, t0 = [], 0.0
    to_s = lambda s: (lambda h, m, x: int(h) * 3600 + int(m) * 60 + float(x.replace(",", ".")))(*s.split(":"))
    for sc in scenes:
        sc = pathlib.Path(sc)
        txt = pathlib.Path(str(sc) + ".srt").read_text(encoding="utf-8")
        for m in re.finditer(r"(\d\d:\d\d:\d\d,\d\d\d) --> (\d\d:\d\d:\d\d,\d\d\d)\n(.+)", txt):
            cues.append((t0 + to_s(m.group(1)), t0 + to_s(m.group(2)), m.group(3)))
        t0 += _duration(sc) + gap
    pathlib.Path(out).write_text(_cues_to_srt(cues), encoding="utf-8")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("engine")
    a = sub.add_parser("tts"); a.add_argument("--text-file", required=True); a.add_argument("--out", required=True)
    a.add_argument("--prev-file"); a.add_argument("--next-file"); a.add_argument("--engine", default="auto")
    b = sub.add_parser("srt"); b.add_argument("--audio"); b.add_argument("--from-scenes", nargs="+"); b.add_argument("--out", required=True)
    b.add_argument("--gap", type=float, default=0.0)
    args = ap.parse_args()
    rd = lambda p: pathlib.Path(p).read_text(encoding="utf-8") if p else None
    if args.cmd == "engine":
        print(engine())
    elif args.cmd == "tts":
        try:
            path, used = tts(rd(args.text_file), args.out, rd(args.prev_file), rd(args.next_file), args.engine)
            print(f"{path}  [{used}]")
        except OutOfCredits as e:
            print("OUT_OF_CREDITS: ElevenLabs is exhausted. Regenerate this whole video with --engine edge.", file=sys.stderr)
            sys.exit(3)
    else:
        if args.from_scenes:
            srt_from_scenes(args.from_scenes, args.out, args.gap)
        elif engine() == "elevenlabs":
            try:
                srt_from_audio(args.audio, args.out)
            except Exception as e:  # noqa: BLE001
                if _is_quota(e):
                    MARKER.write_text(f"ElevenLabs out of credits at {time.ctime()}\n", encoding="utf-8")
                print("STT failed; use: srt --from-scenes <scene mp3s> (each has a .srt next to it)", file=sys.stderr)
                sys.exit(3)
        else:
            print("ElevenLabs exhausted; use: srt --from-scenes <scene mp3s>", file=sys.stderr); sys.exit(3)
        print(args.out)
