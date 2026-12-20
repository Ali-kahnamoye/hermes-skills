"""gaming_kit.py — the verified ffmpeg recipes from the gaming-video-editing skill.

Subcommands
-----------
beatgrid   --bpm 160 --dur 12 [--offset 0]      print beat times as JSON
shot       --src game.mp4 --in 3.2 --dur 1.8 --bpm 160 --beats 3
           [--speed 1.15] [--punch 1.10] [--shake 6] [--flash 0.06]
           [--size 1920x1080] [--fps 60] -o shot.mp4
caption    --in video.mp4 --cues cues.json -o out.mp4
           cues.json: [{"start":0.5,"end":1.6,"text":"ACE","color":"white"}]
meme       --in video.mp4 --png peel.png --start 3.0 --dur 1.2
           [--pos tr|tl|br|bl|center] [--scale 0.32] [--pop 1.08]
           [--blur-bg 0] -o out.mp4
mix        --video video.mp4 --music music.wav [--music-db -18]
           [--sfx whoosh.wav@1.2,impact.wav@4.0] [--duck 0.35]
           [--target -14] -o out.mp4
probe      file.mp4

All renders are H.264/yuv420p at the requested size/fps; audio 48 kHz AAC.
"""
import argparse
import json
import pathlib
import re
import shutil
import subprocess
import sys

FF = shutil.which("ffmpeg") or "ffmpeg"
FP = shutil.which("ffprobe") or "ffprobe"


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        sys.stderr.write("CMD: " + " ".join(cmd) + "\n" + r.stderr[-3000:] + "\n")
        raise SystemExit(1)
    return r


def probe(path):
    out = run([FP, "-v", "error", "-show_entries",
               "format=duration,size,bit_rate:stream=codec_type,codec_name,width,height,r_frame_rate",
               "-of", "json", path]).stdout
    return json.loads(out)


def beatgrid(bpm, dur, offset=0.0):
    beat = 60.0 / bpm
    n = int((dur - offset) / beat) + 1
    return [round(offset + i * beat, 4) for i in range(max(n, 0))]


def shot(a):
    speed = max(a.speed, 0.1)
    src_dur = a.dur  # --dur is the SOURCE slice; output length is beats*60/BPM
    vf = []
    vf.append(f"trim=start={a.inp}:duration={src_dur},setpts=(PTS-STARTPTS)/{speed}")
    if a.punch != 1.0:
        # static punch-in (crop-then-scale); animate with the shake if requested
        vf.append(f"crop=trunc(iw/{a.punch}/2)*2:trunc(ih/{a.punch}/2)*2:"
                  f"x='(iw-ow)/2+{a.shake}*exp(-7*t)*sin(53*t)':"
                  f"y='(ih-oh)/2+{a.shake}*exp(-7*t)*cos(47*t)'")
    elif a.shake:
        vf.append(f"crop=iw-4:ih-4:x='2+{a.shake}*exp(-7*t)*sin(53*t)':"
                  f"y='2+{a.shake}*exp(-7*t)*cos(47*t)'")
    vf.append(f"scale={a.size.replace('x', ':')}:flags=lanczos,setsar=1,fps={a.fps}")
    if a.flash:
        vf.append(f"fade=t=in:st=0:d={a.flash}:color=white")
    vf.append("format=yuv420p")
    vf = ",".join(vf)
    cmd = [FF, "-nostdin", "-v", "error", "-y", "-i", a.src, "-vf", vf, "-an",
           "-t", f"{a.beats * 60.0 / a.bpm:.4f}",
           "-c:v", "libx264", "-preset", "veryfast", "-crf", str(a.crf),
           "-pix_fmt", "yuv420p", "-r", str(a.fps), a.out]
    run(cmd)
    print(f"wrote {a.out} ({a.beats} beats @ {a.bpm} BPM)")


def ass_escape(text):
    return text.replace("\\", r"\\").replace("{", "(").replace("}", ")")


ASS_HEADER = """[Script Info]
ScriptType: v4.00+
PlayResX: {w}
PlayResY: {h}
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Game,{font},{size},&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,-1,0,0,0,100,100,0,0,1,{outline},{shadow},2,60,60,{margin_v},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""


def ts(t):
    h = int(t // 3600)
    m = int((t % 3600) // 60)
    s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"


COLORS = {"white": "&H00FFFFFF", "yellow": "&H0000FFFF", "red": "&H000000FF",
          "blue": "&H00FF0000", "green": "&H0000FF00", "black": "&H00000000"}


def caption(a):
    cues = json.loads(pathlib.Path(a.cues).read_text(encoding="utf-8"))
    info = probe(a.input)
    vs = [s for s in info["streams"] if s["codec_type"] == "video"][0]
    w, h = vs["width"], vs["height"]
    fontsize = max(int(h * a.font_ratio), 18)
    ass = ASS_HEADER.format(w=w, h=h, font=a.font, size=fontsize,
                            outline=max(2, fontsize // 9), shadow=max(1, fontsize // 18),
                            margin_v=int(h * a.bottom_ratio))
    for c in cues:
        color = COLORS.get(c.get("color", "white"), COLORS["white"])
        txt = ass_escape(c["text"]).replace("\n", r"\N")
        anim = r"{\fad(60,60)}" if c.get("fade", True) else ""
        ass += (f"Dialogue: 0,{ts(float(c['start']))},{ts(float(c['end']))},Game,,0,0,0,,"
                f"{anim}{{\\c{color}}}{txt}\n")
    ass_path = pathlib.Path(a.out).with_suffix(".ass").resolve()
    ass_path.write_text(ass, encoding="utf-8")
    font_dir = ""
    if a.font_file and pathlib.Path(a.font_file).exists():
        shutil.copy2(a.font_file, ass_path.parent / pathlib.Path(a.font_file).name)
        font_dir = ":fontsdir=."
    # run from the .ass directory and reference it by bare name: the path may
    # contain characters (backtick, colon) that break the filtergraph parser
    vf = f"ass={ass_path.name}{font_dir},format=yuv420p"
    input_path = str(pathlib.Path(a.input).resolve())
    out_path = str(pathlib.Path(a.out).resolve())
    r = subprocess.run([FF, "-nostdin", "-v", "error", "-y", "-i", input_path, "-vf", vf,
                        "-c:v", "libx264", "-preset", "veryfast", "-crf", str(a.crf),
                        "-c:a", "copy", out_path],
                       cwd=str(ass_path.parent), capture_output=True, text=True)
    if r.returncode != 0:
        sys.stderr.write(r.stderr[-3000:] + chr(10))
        raise SystemExit(1)
    print(f"wrote {a.out} + {ass_path}")


def meme(a):
    info = probe(a.input)
    vs = [s for s in info["streams"] if s["codec_type"] == "video"][0]
    w, h = vs["width"], vs["height"]
    dur = float(info["format"]["duration"])
    pw = int(w * a.scale)
    pos = {"tr": (w - pw - int(w * 0.04), int(h * 0.06)),
           "tl": (int(w * 0.04), int(h * 0.06)),
           "br": (w - pw - int(w * 0.04), h - int(h * 0.06) - pw),
           "bl": (int(w * 0.04), h - int(h * 0.06) - pw),
           "center": ((w - pw) // 2, (h - pw) // 2)}[a.pos]
    # pop-in: start at 65% scale, overshoot to a.pop, settle at 100% within 0.25 s
    end = min(a.start + a.dur, dur - 0.05)
    pop = (f"if(lt(t,{a.start}),0.0001,"
           f"if(lt(t,{a.start}+0.12),0.65+0.35*((t-{a.start})/0.12)*{a.pop},"
           f"if(lt(t,{a.start}+0.30),{a.pop}-({a.pop}-1)*((t-{a.start}-0.12)/0.18),1)))")
    chain = [f"[0:v]scale={w}:{h},format=yuv420p[base]"]
    if a.blur_bg:
        chain = [f"[0:v]split=2[b0][b1];"
                 f"[b1]gblur=sigma={a.blur_bg},eq=brightness=-0.06[bg];"
                 f"[b0][bg]blend=all_mode=normal:all_opacity=0.55[base]"]
    chain.append(f"[1:v]scale={pw}:-2,format=rgba,"
                 f"scale=w='iw*({pop})':h=-2:eval=frame[img]")
    chain.append(f"[base][img]overlay=x={pos[0]}:y={pos[1]}:enable='between(t,{a.start},{end})':"
                 f"format=auto,format=yuv420p[v]")
    run([FF, "-nostdin", "-v", "error", "-y", "-i", a.input, "-i", a.png,
         "-filter_complex", ";".join(chain), "-map", "[v]", "-map", "0:a?",
         "-c:v", "libx264", "-preset", "veryfast", "-crf", str(a.crf),
         "-c:a", "copy", a.out])
    print(f"wrote {a.out}")


def parse_sfx(spec):
    out = []
    for item in (spec or "").split(","):
        if not item.strip():
            continue
        path, _, t = item.rpartition("@")
        if not path:
            raise SystemExit(f"bad --sfx item: {item} (want file.wav@seconds)")
        out.append((path, float(t)))
    return out


def measure_lufs(path):
    r = subprocess.run([FF, "-hide_banner", "-nostdin", "-i", path, "-filter_complex",
                        "ebur128", "-f", "null", "-"], capture_output=True, text=True)
    m = re.findall(r"I:\s*(-?[0-9.]+) LUFS", r.stderr)
    return float(m[-1]) if m else None


def mix(a):
    info = probe(a.video)
    dur = float(info["format"]["duration"])
    has_audio = any(st["codec_type"] == "audio" for st in info["streams"])
    sfx = parse_sfx(a.sfx)
    inputs = [a.video] + [p for p, _ in sfx] + [a.music]
    music_idx = 1 + len(sfx)
    fc = [f"[{music_idx}:a]atrim=0:{dur},asetpts=N/SR/TB,volume={a.music_db}dB,"
          f"aformat=channel_layouts=stereo[m]"]
    clean = ["[m]"]
    if has_audio:
        fc.append("[m][0:a]sidechaincompress=threshold=0.03:ratio=8:attack=15:release=350[mduck]")
        clean = ["[0:a]", "[mduck]"]
    for i, (p, t) in enumerate(sfx):
        fc.append(f"[{i+1}:a]adelay={int(t*1000)}|{int(t*1000)},volume=-3dB[s{i}]")
        clean.append(f"[s{i}]")
    tmp = pathlib.Path(a.out).with_suffix(".mix.wav")
    fc.append("".join(clean) + f"amix=inputs={len(clean)}:normalize=0:dropout_transition=0[a]")
    run([FF, "-nostdin", "-v", "error", "-y", *sum([["-i", q] for q in inputs], []),
         "-filter_complex", ";".join(fc), "-map", "[a]", "-t", f"{dur:.3f}",
         "-c:a", "pcm_s16le", str(tmp)])
    lufs = measure_lufs(str(tmp))
    gain = a.target - lufs if lufs is not None else 0.0
    run([FF, "-nostdin", "-v", "error", "-y", "-i", a.video, "-i", str(tmp),
         "-filter_complex", f"[1:a]volume={gain:.2f}dB,alimiter=limit=0.891[a]",
         "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
         "-movflags", "+faststart", "-t", f"{dur:.3f}", a.out])
    tmp.unlink(missing_ok=True)
    print(f"wrote {a.out} (mixed {len(clean)} tracks, {lufs} LUFS -> {a.target} LUFS, gain {gain:+.1f} dB)")


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("probe"); p.add_argument("file")

    p = sub.add_parser("beatgrid")
    p.add_argument("--bpm", type=float, required=True)
    p.add_argument("--dur", type=float, required=True)
    p.add_argument("--offset", type=float, default=0.0)

    p = sub.add_parser("shot")
    p.add_argument("--src", required=True); p.add_argument("--in", dest="inp", type=float, required=True)
    p.add_argument("--dur", type=float, required=True)
    p.add_argument("--bpm", type=float, default=160.0)
    p.add_argument("--beats", type=float, required=True)
    p.add_argument("--speed", type=float, default=1.0)
    p.add_argument("--punch", type=float, default=1.0)
    p.add_argument("--shake", type=float, default=0.0)
    p.add_argument("--flash", type=float, default=0.0)
    p.add_argument("--size", default="1920x1080")
    p.add_argument("--fps", type=int, default=60)
    p.add_argument("--crf", type=int, default=19)
    p.add_argument("-o", dest="out", required=True)

    p = sub.add_parser("caption")
    p.add_argument("--in", dest="input", required=True); p.add_argument("--cues", required=True)
    p.add_argument("--font", default="Impact"); p.add_argument("--font-file", default="C:/Windows/Fonts/impact.ttf")
    p.add_argument("--font-ratio", type=float, default=0.055)
    p.add_argument("--bottom-ratio", type=float, default=0.12)
    p.add_argument("--crf", type=int, default=19)
    p.add_argument("-o", dest="out", required=True)

    p = sub.add_parser("meme")
    p.add_argument("--in", dest="input", required=True); p.add_argument("--png", required=True)
    p.add_argument("--start", type=float, required=True); p.add_argument("--dur", type=float, default=1.2)
    p.add_argument("--pos", default="tr", choices=["tr", "tl", "br", "bl", "center"])
    p.add_argument("--scale", type=float, default=0.32)
    p.add_argument("--pop", type=float, default=1.08)
    p.add_argument("--blur-bg", type=float, default=0)
    p.add_argument("--crf", type=int, default=19)
    p.add_argument("-o", dest="out", required=True)

    p = sub.add_parser("mix")
    p.add_argument("--video", required=True); p.add_argument("--music", required=True)
    p.add_argument("--music-db", type=float, default=-18)
    p.add_argument("--sfx", default="")
    p.add_argument("--duck", type=float, default=0.35, help="residual music level while voice plays")
    p.add_argument("--target", type=float, default=-14)
    p.add_argument("-o", dest="out", required=True)

    a = ap.parse_args()
    if a.cmd == "probe":
        print(json.dumps(probe(a.file), indent=1))
    elif a.cmd == "beatgrid":
        print(json.dumps(beatgrid(a.bpm, a.dur, a.offset)))
    elif a.cmd == "shot":
        shot(a)
    elif a.cmd == "caption":
        caption(a)
    elif a.cmd == "meme":
        meme(a)
    elif a.cmd == "mix":
        mix(a)


if __name__ == "__main__":
    main()
