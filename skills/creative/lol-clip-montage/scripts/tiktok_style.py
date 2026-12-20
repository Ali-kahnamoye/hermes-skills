"""tiktok_style.py - build a TikTok single-play short measured from @saintdoran.

The style (58 videos measured): one continuous play, 1080x1920, 60 fps
from a 60 fps source, 12-35 s, gameplay panel ~91% width / ~72% height over a
blurred-fill background, 2-4 big caption lines over the action (white with one
yellow accent), punch-in on the decisive moment, loud mix (~-10 LUFS).

This script cuts ONE play from a source recording, reframes it vertically,
adds punch-in + captions, and mixes the original audio loud. Captions must be
backed by what is on screen (HUD/OCR/text you verified) - pass them explicitly.

Usage:
  python tiktok_style.py --src "G:/lol video/game play/STG vs Inks [qE2WAmloW0E].mp4" \
      --in 5743.6 --out 5775.0 --punch-at 5744.6 \
      --caption 5745.0:5747.5:"اولین کیل" --caption 5754.2:5756.2:"لجندری" \
      --caption 5775.2:5777.4:"شات‌داون" -o short.mp4

Notes:
  --in/--out/--punch-at are SOURCE seconds; --caption is SOURCE start:end:text
  (converted to output time automatically). Captions render with drawtext +
  text_shaping (libfribidi), so Persian is passed in logical order.
  --bg blur|black|source selects the out-of-panel fill (style median is mixed).
"""
import argparse
import json
import os
import shutil
import subprocess
import sys

FF = shutil.which("ffmpeg") or "ffmpeg"
FP = shutil.which("ffprobe") or "ffprobe"
W, H = 1080, 1920
PANEL_W_FRAC = 0.91
PANEL_H_FRAC = 0.72


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        sys.stderr.write("CMD: " + " ".join(cmd) + "\n" + r.stderr[-3000:] + "\n")
        raise SystemExit(1)
    return r


def base_run(cmd, workdir):
    r = subprocess.run(cmd, capture_output=True, text=True, cwd=workdir)
    if r.returncode != 0:
        sys.stderr.write("CMD: " + " ".join(cmd) + "\n" + r.stderr[-3000:] + "\n")
        raise SystemExit(1)
    return r


def probe(path):
    out = run([FP, "-v", "error", "-show_entries",
               "format=duration:stream=codec_type,width,height,r_frame_rate",
               "-of", "json", path]).stdout
    j = json.loads(out)
    v = next(s for s in j["streams"] if s["codec_type"] == "video")
    return {"dur": float(j["format"]["duration"]), "w": v["width"], "h": v["height"],
            "fps": v["r_frame_rate"], "has_audio": any(s["codec_type"] == "audio" for s in j["streams"])}


def dt_escape(text):
    return (text.replace("\\", r"\\").replace("'", r"\'").replace(":", r"\:")
                .replace("%", r"\%").replace(",", r"\,")
                .replace("[", r"\[").replace("]", r"\]"))


def build(a):
    info = probe(a.src)
    t0, t1 = float(a.inp), float(a.out_t)
    if t1 <= t0:
        raise SystemExit("--out must be after --in")
    dur = t1 - t0
    fps = info["fps"] if info["fps"].endswith("/1") or "/" in info["fps"] else "60"
    pw = int(W * PANEL_W_FRAC) // 2 * 2
    ph = int(H * PANEL_H_FRAC) // 2 * 2
    py = (H - ph) // 2
    px = (W - pw) // 2

    # --- background fill
    if a.bg == "black":
        bg_chain = f"color=c=black:s={W}x{H}:r={fps}:d={dur:.3f}[bg]"
    else:
        bg_chain = (f"[0:v]trim=start={t0}:duration={dur},setpts=PTS-STARTPTS,"
                    f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},"
                    f"gblur=sigma=22,eq=brightness=-0.12:saturation=0.9[bg]")

    # --- gameplay panel with punch-in on the decisive moment
    p_in = max(t0, float(a.punch_at) if a.punch_at is not None else t0 + dur / 2)
    p_rel = p_in - t0
    zoom = a.punch  # e.g. 1.10
    zexpr = (f"if(between(t,{p_rel:.3f},{p_rel + a.punch_dur:.3f}),{zoom},1.0)")
    panel = (
        f"[0:v]trim=start={t0}:duration={dur},setpts=PTS-STARTPTS,"
        f"scale={pw}:{ph}:force_original_aspect_ratio=increase,"
        f"crop=w='iw/{zexpr}':h='ih/{zexpr}':x='(iw-ow)/2':y='(ih-oh)/2',"
        f"scale={pw}:{ph}:flags=lanczos,setsar=1[panel]"
    )

    # --- captions (source time -> output time)
    # drawtext inside filter_complex cannot take a path with ':': stage the font
    # next to the output and reference it by bare name (run with cwd=out dir).
    out_abs = os.path.abspath(a.out)
    workdir = os.path.dirname(out_abs)
    font_name = os.path.basename(a.font)
    shutil.copy2(a.font, os.path.join(workdir, font_name))
    draw = []
    font = font_name
    fs = a.font_size
    for cap in a.caption or []:
        s, e, text = cap.split(":", 2)
        s, e = float(s) - t0, float(e) - t0
        if e <= 0 or s >= dur:
            continue
        s, e = max(0.0, s), min(dur, e)
        color = "0xFFD84D" if a.accent and draw.__len__() % 2 else "white"
        draw.append(
            f"drawtext=fontfile='{font}':text='{dt_escape(text)}':fontsize={fs}:"
            f"fontcolor={color}:borderw={max(3, fs // 12)}:bordercolor=black:"
            f"x=(w-text_w)/2:y={int(H * 0.30)}+{len(draw) * int(fs * 1.35)}:"
            f"text_shaping=1:fix_bounds=1:enable='between(t,{s:.3f},{e:.3f})'"
        )
    cap_chain = ""
    if draw:
        cap_chain = "[mix]" + ",".join(draw) + "[vout]"
    else:
        cap_chain = "[mix]null[vout]"

    audio_chain = ""
    if info["has_audio"]:
        af = f"loudnorm=I={a.lufs}:TP=-1.0:LRA=9"
        audio_chain = (f";[0:a]atrim=start={t0}:duration={dur},asetpts=PTS-STARTPTS,"
                       f"{af},aresample=48000[aout]")

    fc = ";".join([
        bg_chain,
        panel,
        f"[bg][panel]overlay=x={px}:y={py}:shortest=1[mix]",
        cap_chain,
    ]) + audio_chain

    cmd = [FF, "-nostdin", "-v", "error", "-y", "-i", a.src,
           "-filter_complex", fc, "-map", "[vout]",
           "-t", f"{dur:.3f}", "-r", str(fps),
           "-c:v", "libx264", "-preset", "medium", "-crf", str(a.crf), "-pix_fmt", "yuv420p"]
    if info["has_audio"]:
        cmd += ["-map", "[aout]", "-c:a", "aac", "-b:a", "192k", "-ar", "48000"]
    cmd += ["-movflags", "+faststart", os.path.basename(out_abs)]
    base_run(cmd, workdir)
    print(f"wrote {a.out} ({dur:.1f}s, panel {pw}x{ph} at {px},{py}, bg={a.bg}, LUFS target {a.lufs})")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", required=True)
    ap.add_argument("--in", dest="inp", required=True)
    ap.add_argument("--out", dest="out_t", required=True)
    ap.add_argument("--punch-at", type=float, default=None)
    ap.add_argument("--punch", type=float, default=1.10)
    ap.add_argument("--punch-dur", type=float, default=1.6)
    ap.add_argument("--caption", action="append")
    ap.add_argument("--accent", type=int, default=1)
    ap.add_argument("--bg", choices=["blur", "black"], default="blur")
    ap.add_argument("--font", default="C:/Windows/Fonts/tahomabd.ttf")
    ap.add_argument("--font-size", type=int, default=64)
    ap.add_argument("--lufs", type=float, default=-10.0)
    ap.add_argument("--crf", type=int, default=19)
    ap.add_argument("-o", "--output", required=True, dest="out")
    a, unknown = ap.parse_known_args()
    if unknown:
        raise SystemExit(f"unknown arguments: {unknown}")
    build(a)


if __name__ == "__main__":
    main()
