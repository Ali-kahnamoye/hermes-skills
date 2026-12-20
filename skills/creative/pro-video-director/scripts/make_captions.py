#!/usr/bin/env python3
"""make_captions.py - word-level ASS captions (progressive reveal + active-word highlight).

Two sources of timing:
  --words words.json     [{"start":0.12,"end":0.40,"text":"سلام"}, ...]  (seconds)
  --src talk.mp4         extracts 16 kHz mono audio and runs faster-whisper
                         with word_timestamps=True (--lang/--model)

Two looks:
  --style fun     big, bold, bottom-center, words revealed as spoken, active word
                  highlighted, short chunks (<= --max-chars)
  --style formal  full sentence per event, small clean type, no highlight

Then burn it in:  ffmpeg -i talk.mp4 -vf "ass=captions.ass" -c:a copy out.mp4

Usage:
  python make_captions.py --words w.json --size 1920x1080 --style fun -o cap.ass
  python make_captions.py --src talk.mp4 --lang fa --model small --style fun -o cap.ass
"""
import argparse, json, os, subprocess, sys, wave

ASS_HEAD = """[Script Info]
ScriptType: v4.00+
PlayResX: {w}
PlayResY: {h}
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,{font},{size},{primary},{primary},{outline},{back},{bold},0,0,0,100,100,0,0,1,{border},{shadow},2,{ml},{mr},{mv},1
Style: Hi,{font},{size},{hi},{hi},{outline},{back},{bold},0,0,0,100,100,0,0,1,{border},{shadow},2,{ml},{mr},{mv},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""

def ts(t):
    t = max(0.0, t)
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h:d}:{m:02d}:{s:05.2f}"

def transcribe(src, lang, model_name):
    wav = os.path.join(os.environ.get("TMPDIR", "."), "_cap16k.wav")
    subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-i", src,
                    "-vn", "-ac", "1", "-ar", "16000", wav], check=True)
    import numpy as np
    from faster_whisper import WhisperModel
    with wave.open(wav, "rb") as w:
        audio = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
    model = WhisperModel(model_name, device="cpu", compute_type="int8")
    segs, info = model.transcribe(audio, language=lang, beam_size=5, vad_filter=True,
                                  word_timestamps=True, condition_on_previous_text=False)
    words, text = [], []
    for seg in segs:
        for w in seg.words or []:
            if w.word.strip():
                words.append({"start": float(w.start), "end": float(w.end), "text": w.word.strip()})
        text.append(seg.text.strip())
    print(f"# lang={info.language} p={info.language_probability:.2f} words={len(words)}", file=sys.stderr)
    print(" ".join(text), file=sys.stderr)
    return words

def chunk(words, max_chars, max_dur, gap_break):
    out, cur = [], []
    for w in words:
        if cur:
            dur = w["end"] - cur[0]["start"]
            chars = len(" ".join(x["text"] for x in cur)) + 1 + len(w["text"])
            gap = w["start"] - cur[-1]["end"]
            if dur > max_dur or chars > max_chars or gap > gap_break:
                out.append(cur); cur = []
        cur.append(w)
    if cur:
        out.append(cur)
    return out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--words"); ap.add_argument("--src")
    ap.add_argument("--lang", default="fa"); ap.add_argument("--model", default="small")
    ap.add_argument("--style", default="fun", choices=["fun", "formal"])
    ap.add_argument("--size", default="1080x1920")
    ap.add_argument("-o", "--out", required=True)
    ap.add_argument("--font", default="Tahoma")
    ap.add_argument("--max-chars", type=int, default=26)
    ap.add_argument("--max-dur", type=float, default=3.2)
    ap.add_argument("--gap-break", type=float, default=0.6)
    ap.add_argument("--shift", type=float, default=0.0, help="add to every timestamp (cut-time origin)")
    a = ap.parse_args()

    if a.words:
        words = json.load(open(a.words, encoding="utf-8"))
    elif a.src:
        words = transcribe(a.src, a.lang, a.model)
    else:
        sys.exit("need --words or --src")
    if a.shift:
        for w in words:
            w["start"] += a.shift; w["end"] += a.shift
    if not words:
        sys.exit("no words (silence or ASR miss) - captions not written")

    w_, h_ = (int(x) for x in a.size.lower().split("x"))
    fun = a.style == "fun"
    size = int(h_ * (0.048 if fun else 0.038))
    head = ASS_HEAD.format(
        w=w_, h=h_, font=a.font, size=size, bold=(-1 if fun else 0),
        primary="&H00FFFFFF", hi="&H0000F0FF" if fun else "&H00FFFFFF",
        outline="&H00000000", back="&H80000000",
        border=3 if fun else 2, shadow=1 if fun else 0,
        ml=w_ // 12, mr=w_ // 12, mv=int(h_ * (0.11 if fun else 0.07)))
    lines = []
    next_start = [words[i + 1]["start"] if i + 1 < len(words) else None for i in range(len(words))]
    pos = {id(w): i for i, w in enumerate(words)}
    for c in chunk(words, a.max_chars, a.max_dur, a.gap_break):
        start, end = c[0]["start"], c[-1]["end"]
        if not fun:
            lines.append(f"Dialogue: 0,{ts(start)},{ts(end)},Cap,,0,0,0,,{' '.join(x['text'] for x in c)}")
            continue
        for i, w in enumerate(c):
            s = w["start"]
            ns = next_start[pos[id(w)]]
            e = w["end"] + 0.30 if ns is None else min(w["end"] + 0.30, ns)
            if e - s <= 0.02:
                continue
            before = " ".join(x["text"] for x in c[:i])
            body = (f"{before} " if before else "") + "{\\c&H0000F0FF&}" + w["text"]
            lines.append(f"Dialogue: 0,{ts(s)},{ts(e)},Cap,,0,0,0,,{body}")
    open(a.out, "w", encoding="utf-8-sig").write(head + "\n".join(lines) + "\n")
    print(f"ass={a.out} events={len(lines)}")
    if a.src:
        json.dump(words, open(a.out + ".words.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

if __name__ == "__main__":
    main()
