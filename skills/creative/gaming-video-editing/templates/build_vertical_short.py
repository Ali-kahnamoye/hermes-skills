"""Template: build a 160 BPM vertical gaming Short end-to-end with gaming_kit.py.

Verified output on this host: 1080x1920@60, ~8 s, captions + meme + 8-track mix at -14 LUFS.

Usage:
  python build_vertical_short.py --src gameplay.mp4 --music bed.wav --out final.mp4 \
      [--kit path/to/gaming_kit.py] [--work workdir]

Everything is expressed in beats. A shot line is:
  (in_seconds, speed, beats, punch, flash)
The render asserts every shot's duration equals beats*60/BPM before concatenation, so a clamped
in-point fails loudly instead of silently drifting the grid.
"""
import argparse
import json
import pathlib
import subprocess
import sys

BPM = 160.0
BEAT = 60.0 / BPM

# ---- the edit plan (edit me) -------------------------------------------------
SHOTS = [
    (1.00, 1.00, 4, 1.08, 0.05),   # hook, hard punch
    (2.30, 1.15, 4, 1.12, 0.00),
    (3.90, 0.70, 6, 1.06, 0.04),   # slow-mo breath
    (5.10, 1.25, 4, 1.15, 0.04),   # rapid
    (6.30, 0.85, 4, 1.10, 0.00),
    (7.35, 1.00, 2, 1.18, 0.05),   # button
]
CAPTIONS = [
    {"start": 0.10, "end": 1.30, "text": "ACE?!", "color": "yellow"},
    {"start": 1.55, "end": 2.90, "text": "4 MAN ULT", "color": "white"},
    {"start": 3.00, "end": 4.10, "text": "1v9?", "color": "red"},
    {"start": 5.60, "end": 6.40, "text": "GG", "color": "white"},
]
MEME = {"png": "meme.png", "start": 3.05, "dur": 1.0, "pos": "tr", "scale": 0.34, "blur_bg": 4}
SFX = [("boom.wav", 0.02), ("whoosh.wav", 1.45), ("whoosh.wav", 2.95),
       ("impact.wav", 3.02), ("whoosh.wav", 4.45), ("riser.wav", 5.10),
       ("impact.wav", 6.35)]
MUSIC_DB = -10
TARGET_LUFS = -14
# -----------------------------------------------------------------------------


def run(cmd, **kw):
    r = subprocess.run(cmd, capture_output=True, text=True, **kw)
    if r.returncode != 0:
        sys.stderr.write(" ".join(str(c) for c in cmd) + "\n" + r.stderr[-2000:] + "\n")
        raise SystemExit(1)


def dur_of(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                        "-of", "csv=p=0", str(path)], capture_output=True, text=True)
    return float(r.stdout.strip())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", required=True)
    ap.add_argument("--music", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--kit", default=str(pathlib.Path(__file__).resolve().parent.parent / "scripts" / "gaming_kit.py"))
    ap.add_argument("--sfx-dir", default="sfx")
    ap.add_argument("--meme", default="")
    ap.add_argument("--work", default="build")
    a = ap.parse_args()
    py = sys.executable
    kit = str(pathlib.Path(a.kit).resolve())
    W = pathlib.Path(a.work)
    W.mkdir(parents=True, exist_ok=True)

    segs = []
    for i, (inp, speed, beats, punch, flash) in enumerate(SHOTS):
        expect = beats * BEAT
        out = W / f"shot{i:02d}.mp4"
        run([py, kit, "shot", "--src", a.src, "--in", f"{inp:.3f}",
             "--dur", f"{expect * speed:.3f}", "--bpm", str(BPM), "--beats", str(beats),
             "--speed", f"{speed:.2f}", "--punch", f"{punch:.3f}",
             "--shake", "7" if beats <= 2 else "4", "--flash", f"{flash:.3f}",
             "--size", "1080x1920", "--fps", "60", "-o", str(out)])
        got = dur_of(out)
        assert abs(got - expect) < 0.02, f"shot {i}: {got:.3f}s != {expect:.3f}s (in-point clamped?)"
        segs.append(out)

    concat = W / "concat.txt"
    concat.write_text("".join(f"file '{p.resolve().as_posix()}'\n" for p in segs), encoding="utf-8")
    timeline = W / "timeline.mp4"
    run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0",
         "-i", str(concat), "-c", "copy", str(timeline)])

    graded = W / "graded.mp4"
    run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(timeline), "-vf",
         "eq=contrast=1.10:saturation=1.18:gamma=0.99,"
         "unsharp=5:5:0.6:5:5:0.0,vignette=angle=PI/5,format=yuv420p",
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "19",
         "-pix_fmt", "yuv420p", "-r", "60", str(graded)])

    cues = W / "cues.json"
    cues.write_text(json.dumps(CAPTIONS), encoding="utf-8")
    capped = W / "capped.mp4"
    run([py, kit, "caption", "--in", str(graded), "--cues", str(cues),
         "--font", "Impact", "-o", str(capped)])

    current = capped
    if a.meme:
        memed = W / "memed.mp4"
        run([py, kit, "meme", "--in", str(current), "--png", a.meme,
             "--start", str(MEME["start"]), "--dur", str(MEME["dur"]),
             "--pos", MEME["pos"], "--scale", str(MEME["scale"]),
             "--blur-bg", str(MEME["blur_bg"]), "-o", str(memed)])
        current = memed

    sfx = pathlib.Path(a.sfx_dir)
    sfx_arg = ",".join(f"{(sfx / n).resolve()}@{t:.3f}" for n, t in SFX if (sfx / n).exists())
    run([py, kit, "mix", "--video", str(current), "--music", a.music,
         "--music-db", str(MUSIC_DB), "--sfx", sfx_arg, "--target", str(TARGET_LUFS),
         "-o", a.out])
    print("FINAL", pathlib.Path(a.out).resolve(), f"{dur_of(a.out):.2f}s")


if __name__ == "__main__":
    main()
