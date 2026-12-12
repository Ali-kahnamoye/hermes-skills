#!/usr/bin/env python3
"""
bake_title.py — text -> transparent PNG title card (real complex-text shaping), or burn
subtitles into a video. Mandatory for Persian/Arabic: Blender's own text strips do NOT shape
Arabic script (verified: the same string renders 396 px wide in Blender vs 283 px shaped by
ffmpeg/harfbuzz), so bake the text with ffmpeg and use the PNG as an image strip.

  # single line, transparent PNG
  python3 bake_title.py --text "سلام دنیا" --font "Segoe UI" --size 64 \
      --out title.png --width 1280 --height 200 --valign center --border 3 --shadow 2

  # multi-line: pass real newlines or literal \\n
  python3 bake_title.py --text "خط اول\\nخط دوم" --size 48 --out card.png

  # burn subtitles into a rendered video (.srt/.ass), re-encode video, copy audio
  python3 bake_title.py --subs movie.srt --in rendered.mp4 --out final.mp4

Why drawtext and not libass: the `subtitles` filter renders onto YUV and hands back alpha=0
everywhere (verified with Blender's own image loader), so it cannot produce an overlay PNG.
drawtext keeps the alpha channel.
"""
import argparse
import glob
import os
import re
import shutil
import subprocess
import sys
import tempfile

FF = os.environ.get("FFMPEG") or shutil.which("ffmpeg") or \
    r"C:/Users/nightmare`/AppData/Local/hermes/tools/ffmpeg-9.0.1-win32-x64/bin/ffmpeg"

FONT_DIRS = [r"C:/Windows/Fonts", os.path.expandvars(r"%LOCALAPPDATA%/Microsoft/Windows/Fonts")]
FONT_ALIASES = {
    "segoe ui": "segoeui.ttf", "tahoma": "tahoma.ttf", "arial": "arial.ttf",
    "times new roman": "times.ttf", "calibri": "calibri.ttf", "verdana": "verdana.ttf",
    "consolas": "consola.ttf", "vazirmatn": "Vazirmatn-Regular.ttf", "vazir": "Vazirmatn-Regular.ttf",
}


def esc(p):
    """escape a path for use inside an ffmpeg filter string"""
    return p.replace("\\", "/").replace(":", "\\:")


def find_font(name):
    if os.path.exists(name):
        return name
    key = name.lower().strip()
    cand = FONT_ALIASES.get(key)
    if cand:
        for d in FONT_DIRS:
            p = os.path.join(d, cand)
            if os.path.exists(p):
                return p
    pat = re.sub(r"[^a-z0-9]", "", key)
    for d in FONT_DIRS:
        for f in glob.glob(os.path.join(d, "*.ttf")) + glob.glob(os.path.join(d, "*.otf")):
            if re.sub(r"[^a-z0-9]", "", os.path.basename(f).lower()).startswith(pat):
                return f
    raise SystemExit(f"font not found: {name!r} (pass a .ttf path instead)")


def lines_of(text, wrap):
    text = re.sub(r"\\n|\r\n", "\n", text)
    out = []
    for raw in text.split("\n"):
        if not wrap:
            out.append(raw)
            continue
        cur = ""
        for w in raw.split(" "):
            if len(cur) + len(w) + 1 > wrap and cur:
                out.append(cur)
                cur = w
            else:
                cur = (cur + " " + w).strip()
        out.append(cur)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--text")
    ap.add_argument("--font", default="Segoe UI")
    ap.add_argument("--size", type=int, default=64)
    ap.add_argument("--color", default="white")
    ap.add_argument("--border", type=float, default=0, help="outline width in px")
    ap.add_argument("--border-color", default="black@0.85")
    ap.add_argument("--shadow", type=float, default=0, help="shadow offset in px")
    ap.add_argument("--wrap", type=int, default=0, help="wrap after N characters")
    ap.add_argument("--align", default="center", choices=["left", "center", "right"])
    ap.add_argument("--valign", default="center", choices=["top", "center", "bottom"])
    ap.add_argument("--margin", type=float, default=40)
    ap.add_argument("--line-spacing", type=float, default=0)
    ap.add_argument("--width", type=int, default=1920)
    ap.add_argument("--height", type=int, default=1080)
    ap.add_argument("--out", required=True)
    ap.add_argument("--subs", help=".srt/.ass to burn (needs --in/--out)")
    ap.add_argument("--in", dest="inp")
    a = ap.parse_args()

    if a.subs:
        assert a.inp, "--subs needs --in"
        cmd = [FF, "-y", "-v", "warning", "-i", a.inp,
               "-vf", f"subtitles='{esc(os.path.abspath(a.subs))}'",
               "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-c:a", "copy", a.out]
        return subprocess.run(cmd).returncode

    assert a.text, "--text or --subs required"
    font = find_font(a.font)
    tmp = tempfile.mkdtemp(prefix="bake_title_")
    txt = os.path.join(tmp, "t.txt")
    with open(txt, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines_of(a.text, a.wrap)))

    x = {"left": str(int(a.margin)),
         "center": "(w-text_w)/2",
         "right": f"w-text_w-{int(a.margin)}"}[a.align]
    y = {"top": str(int(a.margin)),
         "center": "(h-text_h)/2",
         "bottom": f"h-text_h-{int(a.margin)}"}[a.valign]

    dt = (f"drawtext=fontfile='{esc(font)}':textfile='{esc(txt)}':"
          f"fontsize={a.size}:fontcolor={a.color}:x={x}:y={y}")
    if a.line_spacing:
        dt += f":line_spacing={int(a.line_spacing)}"
    if a.border:
        dt += f":borderw={int(a.border)}:bordercolor={a.border_color}"
    if a.shadow:
        dt += f":shadowx={int(a.shadow)}:shadowy={int(a.shadow)}:shadowcolor=black@0.6"

    cmd = [FF, "-y", "-v", "error", "-f", "lavfi",
           "-i", f"color=c=black@0.0:s={a.width}x{a.height}:d=1,format=rgba",
           "-vf", dt, "-frames:v", "1", "-pix_fmt", "rgba", a.out]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        print(r.stderr[-1200:], file=sys.stderr)
        return r.returncode
    print(f"WROTE {os.path.abspath(a.out)}  {os.path.getsize(a.out)} bytes  "
          f"font={font}  lines={len(lines_of(a.text, a.wrap))}")
    shutil.rmtree(tmp, ignore_errors=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
