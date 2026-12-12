#!/usr/bin/env python3
"""qc_video.py — ground-truth QC for a rendered edit, no eyeballs required.

Pulls frames with ffmpeg, measures regions and audio levels, prints PASS/FAIL.

  python3 qc_video.py out/test_edit.mp4
"""
import json
import subprocess
import sys
import os
import shutil

FF = os.environ.get("FFMPEG") or shutil.which("ffmpeg") or \
    r"C:/Users/nightmare`/AppData/Local/hermes/tools/ffmpeg-9.0.1-win32-x64/bin/ffmpeg"


def frame_rgb(video, t, w=1280, h=720):
    """raw rgb24 bytes of one frame at time t"""
    out = subprocess.run([FF, "-v", "error", "-ss", str(t), "-i", video, "-frames:v", "1",
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         capture_output=True, check=True).stdout
    return out


def region_stats(buf, w, x, y, rw, rh):
    px, mx, mn, n = [0, 0, 0], [0, 0, 0], [255, 255, 255], 0
    for yy in range(y, min(y + rh, 720)):
        base = (yy * w + x) * 3
        for xx in range(rw):
            i = base + xx * 3
            if i + 2 >= len(buf):
                break
            r, g, b = buf[i], buf[i + 1], buf[i + 2]
            for k, v in enumerate((r, g, b)):
                px[k] += v
                if v > mx[k]:
                    mx[k] = v
                if v < mn[k]:
                    mn[k] = v
            n += 1
    return {"mean": [round(c / max(1, n), 1) for c in px], "max": mx, "min": mn, "px": n}


def count_pred(buf, w, x, y, rw, rh, pred):
    c = 0
    for yy in range(y, min(y + rh, 720)):
        base = (yy * w + x) * 3
        for xx in range(rw):
            i = base + xx * 3
            r, g, b = buf[i], buf[i + 1], buf[i + 2]
            if pred(r, g, b):
                c += 1
    return c


def audio_rms(video, start, dur=0.4):
    # astats prints at info level -> must NOT use -v error
    p = subprocess.run([FF, "-hide_banner", "-v", "info", "-ss", str(start), "-t", str(dur), "-i", video,
                        "-vn", "-af", "astats=metadata=1:reset=0", "-f", "null", "-"],
                       capture_output=True, text=True)
    rms = [l.split(":")[-1].strip() for l in p.stderr.splitlines() if "RMS level dB" in l]
    return rms[-1] if rms else "n/a"


def main(video):
    W = int(os.environ.get("W", 1280))
    checks = []

    b = frame_rgb(video, 1.0, W)
    c = region_stats(b, W, W // 2 - 50, 310, 100, 100)
    checks.append(("t=1.0 background is clip A blue (b>r)", c["mean"][2] > c["mean"][0] + 20, c["mean"]))
    pip = region_stats(b, W, 920, 150, 90, 90)
    checks.append(("t=1.0 PIP shows clip B red (r>b)", pip["mean"][0] > pip["mean"][2], pip["mean"]))
    fa = count_pred(b, W, 140, 520, 1000, 140, lambda r, g, bl: r > 190 and g > 190 and bl > 190)
    checks.append(("t=1.0 title PNG (white pixels > 800)", fa > 800, fa))

    b = frame_rgb(video, 3.75, W)
    c = region_stats(b, W, W // 2 - 50, 310, 100, 100)
    mix = c["mean"][0] > 40 and c["mean"][2] > 40
    checks.append(("t=3.75 crossfade mixes A and B (r>40 and b>40)", mix, c["mean"]))

    b = frame_rgb(video, 5.0, W)
    cap = count_pred(b, W, 290, 595, 700, 70, lambda r, g, bl: r > 170 and g > 120 and bl < 140)
    checks.append(("t=5.0 caption text strip visible (yellow px > 200)", cap > 200, cap))

    b = frame_rgb(video, 8.8, W)
    logo = count_pred(b, W, 120, 545, 260, 130, lambda r, g, bl: r > 170 and g > 150 and bl < 140)
    checks.append(("t=8.8 logo image visible (yellow px > 100)", logo > 100, logo))

    b = frame_rgb(video, 9.6, W)
    c = region_stats(b, W, W // 2 - 50, 310, 100, 100)
    checks.append(("t=9.6 fade-to-black strip (mean<12)", max(c["mean"]) < 12, c["mean"]))

    a0, a2, a9 = audio_rms(video, 0.05), audio_rms(video, 2.0), audio_rms(video, 9.7)
    checks.append(("audio present at t=2 (rms > -40 dB)",
                   a2 != "n/a" and float(a2) > -40, a2))
    checks.append(("audio faded out at t=9.7 (rms < t=2)", a9 != "n/a" and float(a9.split()[0]) < float(a2.split()[0]), a9))

    ok = 0
    for name, passed, detail in checks:
        print(("PASS  " if passed else "FAIL  ") + name + f"   -> {detail}")
        ok += bool(passed)
    print(f"\n{ok}/{len(checks)} checks passed")
    return 0 if ok == len(checks) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
