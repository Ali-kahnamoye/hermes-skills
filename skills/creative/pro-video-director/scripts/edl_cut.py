#!/usr/bin/env python3
"""edl_cut.py - tight-cut a talking-head clip by removing silence (both director modes).

Usage:
  python edl_cut.py in.mp4 out.mp4 [--mode fun|formal] [--noise -32dB] [--pad 0.06]
                     [--min-silence 0.25] [--keep-gap 0.12] [--dry-run]

fun    : removes every pause >= --min-silence (default 0.25 s), zero padding
formal : only pauses >= --min-silence (default 0.6 s), keeps --pad breathing room
Writes out.mp4 with video+audio re-encoded once (CRF 20) and prints the cut report.
"""
import argparse, re, subprocess, sys, json, os

def run(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", **kw)

def probe_duration(path):
    r = run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path])
    return float(r.stdout.strip())

def detect_silence(path, noise, min_silence):
    flt = f"silencedetect=noise={noise}:d={min_silence}"
    r = run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-af", flt, "-f", "null", "-"])
    log = r.stderr
    starts = [float(m) for m in re.findall(r"silence_start:\s*([0-9.]+)", log)]
    ends = [float(m) for m in re.findall(r"silence_end:\s*([0-9.]+)", log)]
    return list(zip(starts, ends))

def keep_segments(dur, silences, pad, keep_gap):
    """Invert silence list into speech segments; merge neighbours closer than keep_gap."""
    segs, cursor = [], 0.0
    for s, e in silences:
        if s > cursor:
            segs.append([cursor, min(s, dur)])
        cursor = max(cursor, e)
    if cursor < dur:
        segs.append([cursor, dur])
    out = []
    for s, e in segs:
        s, e = max(0.0, s - pad), min(dur, e + pad)
        if out and s - out[-1][1] <= keep_gap:
            out[-1][1] = e
        else:
            out.append([s, e])
    return [(s, e) for s, e in out if e - s > 0.12]

def build_cmd(path, out, segs):
    parts, chains = [], []
    for i, (s, e) in enumerate(segs):
        chains.append(
            f"[0:v]trim=start={s:.3f}:end={e:.3f},setpts=PTS-STARTPTS[v{i}];"
            f"[0:a]atrim=start={s:.3f}:end={e:.3f},asetpts=PTS-STARTPTS[a{i}]"
        )
        parts.append(f"[v{i}][a{i}]")
    graph = ";".join(chains) + ";" + "".join(parts) + f"concat=n={len(segs)}:v=1:a=1[v][a]"
    return ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-i", path,
            "-filter_complex", graph, "-map", "[v]", "-map", "[a]",
            "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", out]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src"); ap.add_argument("out")
    ap.add_argument("--mode", default="fun", choices=["fun", "formal"])
    ap.add_argument("--noise", default="-32dB")
    ap.add_argument("--min-silence", type=float, default=None)
    ap.add_argument("--pad", type=float, default=None)
    ap.add_argument("--keep-gap", type=float, default=0.12)
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()

    min_sil = a.min_silence if a.min_silence is not None else (0.25 if a.mode == "fun" else 0.6)
    pad = a.pad if a.pad is not None else (0.0 if a.mode == "fun" else 0.10)
    dur = probe_duration(a.src)
    sil = detect_silence(a.src, a.noise, min_sil)
    segs = keep_segments(dur, sil, pad, a.keep_gap)
    kept = sum(e - s for s, e in segs)
    report = {"src": a.src, "dur": round(dur, 2), "mode": a.mode,
              "silences": len(sil), "segments": len(segs),
              "kept": round(kept, 2), "removed": round(dur - kept, 2),
              "plan": [[round(s, 2), round(e, 2)] for s, e in segs]}
    print(json.dumps(report, indent=1))
    if a.dry_run:
        return
    if not segs:
        sys.exit("no speech segments found - lower --noise or raise --min-silence")
    r = run(build_cmd(a.src, a.out, segs))
    if r.returncode:
        sys.exit((r.stderr or "")[-3000:])
    print("out_duration:", round(probe_duration(a.out), 2))
    print("CMD_OK", os.path.abspath(a.out))

if __name__ == "__main__":
    main()
