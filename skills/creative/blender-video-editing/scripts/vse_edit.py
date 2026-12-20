"""
vse_edit.py — headless video editing in Blender's Video Sequence Editor (VSE) from a JSON EDL.

Usage:
    blender -b -P vse_edit.py -- edit.json [--still SECONDS] [--no-render]

EDL (all times in SECONDS; frames are computed from fps):

{
  "resolution": [1920, 1080],
  "fps": 30,
  "out": "out/final.mp4",
  "quality": "HIGH",              // NONE|LOSSLESS|PERC_LOSSLESS|HIGH|MEDIUM|LOW|VERYLOW|LOWEST|CUSTOM
  "preset": "GOOD",               // BEST|GOOD|REALTIME
  "tracks": [
     {"type": "clip", "media": "media/a.mp4", "start": 0, "in": 0.0, "dur": 4.0,
      "channel": 1, "scale": 1.0, "pos": [0, 0], "opacity": 1.0,
      "fade_in": 0.0, "fade_out": 0.0, "volume": 1.0,
      "bright": 0.0, "contrast": 0.0},
     {"type": "image", "media": "media/title.png", "start": 0.5, "dur": 3.0,
      "channel": 6, "scale": 1.0, "pos": [0, 0], "opacity": 1.0, "fade_in": 0.3},
     {"type": "text", "text": "MAIN TITLE", "start": 0.5, "dur": 3.0, "channel": 7,
      "size": 72, "color": [1,1,1,1], "pos": [0.5, 0.82], "align": "CENTER", "shadow": true},
     {"type": "sound", "media": "media/tone.m4a", "start": 0, "in": 0, "dur": 8,
      "channel": 9, "volume": 0.6, "fade_in": 0.5, "fade_out": 1.0},
     {"type": "color", "start": 0, "dur": 0.5, "channel": 1, "color": [0, 0, 0]}
  ],
  "crossfades": [{"a": "clipA", "b": "clipB", "dur": 0.5}],
  "end": 8.0
}

Verified facts (Blender 5.3.1, all checked empirically on this machine):
  * scene.sequence_editor.strips is the collection (4.4+); `.sequences` is gone.
  * Placement: build the strip at frame_start = F - head_trim, then set frame_offset_start = head_trim;
    the strip then covers timeline [F, F+dur) with source [in, in+dur).
    Assigning `left_handle` afterwards RESETS the head trim, so never use it to position.
  * `right_handle = F + dur` trims/extents the tail; length is NOT clamped to the source
    (Blender repeats/holds), so verify with strip.duration vs content_duration.
  * Blend ramps: keyframe strip.blend_alpha with blend_type='ALPHA_OVER'. Keyframes land in
    scene.animation_data.action -> layers[].strips[].channelbags[].fcurves (5.x slotted actions),
    and `keyframe_new_interpolation_type` in prefs does NOT apply in background mode -> linearise
    the fcurves manually (helper below).
  * Rendering needs render.use_sequencer = True and view_transform 'Standard' (AgX washes colours).
"""
import bpy
import json
import os
import sys
import warnings

AUDIO_EXT = {".wav", ".mp3", ".m4a", ".aac", ".flac", ".ogg", ".opus"}
IMAGE_EXT = {".png", ".jpg", ".jpeg", ".webp", ".tif", ".tiff", ".exr", ".bmp"}


# --------------------------------------------------------------------------- utilities
def F(sec, fps):
    """seconds -> frames"""
    return int(round(float(sec) * fps))


def scene_strips(scene):
    if scene.sequence_editor is None:
        scene.sequence_editor_create()
    return scene.sequence_editor.strips


def resolve(base, path):
    return path if os.path.isabs(path) else os.path.join(base, path)


def linearise(strip, prop):
    """Blender 5: fcurves live in action.layers[].strips[].channelbags[].fcurves"""
    ad = bpy.context.scene.animation_data
    if not (ad and ad.action):
        return False
    target = f'strips_all["{strip.name}"].{prop}'
    for layer in ad.action.layers:
        for s in layer.strips:
            for cb in getattr(s, "channelbags", []):
                for fc in cb.fcurves:
                    if target in fc.data_path:
                        for kp in fc.keyframe_points:
                            kp.interpolation = "LINEAR"
                        return True
    return False


def kf(strip, prop, pairs):
    """insert keyframes [(frame, value), ...] on a strip property, then linearise"""
    for fr, val in pairs:
        setattr(strip, prop, val)
        strip.keyframe_insert(prop, frame=fr)
    linearise(strip, prop)


def place(strip, start_f, in_frames, dur_frames):
    """source [in, in+dur) at timeline [start, start+dur); warns if media is short"""
    if in_frames:
        # shifts the strip start to frame_start + in_frames; left_handle_offset is the live
        # property (frame_offset_start is scheduled for removal in Blender 6.0)
        if hasattr(strip, "left_handle_offset"):
            strip.left_handle_offset = in_frames
        else:
            strip.frame_offset_start = in_frames
    strip.right_handle = start_f + dur_frames
    if strip.duration < dur_frames:
        warnings.warn(f'strip "{strip.name}": wanted {dur_frames} frames, got {strip.duration} '
                      f"(source {strip.content_duration} frames, head trim {in_frames})")
    return strip.duration


def setattr_text(st, spec, base):
    st.text = str(spec["text"])
    st.font_size = float(spec.get("size", 64))
    if spec.get("font"):
        st.font = bpy.data.fonts.load(resolve(base, spec["font"]), check_existing=True)
    c = list(spec.get("color", [1, 1, 1, 1]))
    st.color = tuple(c if len(c) == 4 else c + [1.0])
    x, y = spec.get("pos", [0.5, 0.5])
    st.location = (float(x), float(y))
    st.alignment_x = spec.get("align", "CENTER")
    st.anchor_x = spec.get("anchor_x", "CENTER")
    st.anchor_y = spec.get("anchor_y", "CENTER")
    if spec.get("wrap"):
        st.wrap_width = float(spec["wrap"])
    st.use_shadow = bool(spec.get("shadow", False))
    if st.use_shadow:
        st.shadow_color = tuple(spec.get("shadow_color", [0, 0, 0, 0.8]))
        st.shadow_blur = float(spec.get("shadow_blur", 0.35))
    if spec.get("outline"):
        st.use_outline = True
        st.outline_color = tuple(spec.get("outline_color", [0, 0, 0, 1]))


def grade(strip, spec):
    b, c = float(spec.get("bright", 0.0) or 0.0), float(spec.get("contrast", 0.0) or 0.0)
    if b or c:
        m = strip.modifiers.new(name="bc", type="BRIGHT_CONTRAST")
        m.bright = b
        m.contrast = c


def build_track(scene, spec, idx, fps, base):
    kind = spec.get("type")
    media = spec.get("media")
    if media and not kind:
        ext = os.path.splitext(media)[1].lower()
        kind = "sound" if ext in AUDIO_EXT else ("image" if ext in IMAGE_EXT else "movie")
    if kind == "clip":
        kind = "movie"
    name = spec.get("name") or f"{kind or 'item'}{idx}"
    start_s = float(spec.get("start", 0.0) or 0.0)
    in_s = float(spec.get("in", 0.0) or 0.0)
    dur_s = spec.get("dur")
    if dur_s is None:
        dur_s = (float(spec["out"]) - in_s) if spec.get("out") is not None else 3.0
    dur_f, start_f, in_f = max(1, F(dur_s, fps)), F(start_s, fps), F(in_s, fps)
    coll = scene_strips(scene)

    if kind == "text":
        st = coll.new_effect(name=name, type="TEXT", channel=int(spec.get("channel", 6)),
                             frame_start=start_f, length=dur_f)
        setattr_text(st, spec, base)
        return st

    if kind == "color":
        st = coll.new_effect(name=name, type="COLOR", channel=int(spec.get("channel", 1)),
                             frame_start=start_f, length=dur_f)
        st.color = tuple(list(spec.get("color", [0, 0, 0]))[:3])
        return st

    path = resolve(base, media)
    if not os.path.exists(path):
        raise FileNotFoundError(path)
    ch = int(spec.get("channel", 9 if kind == "sound" else 1))
    if kind == "movie":
        st = coll.new_movie(name=name, filepath=path, channel=ch, frame_start=start_f - in_f)
    elif kind == "image":
        st = coll.new_image(name=name, filepath=path, channel=ch, frame_start=start_f - in_f)
    elif kind == "sound":
        st = coll.new_sound(name=name, filepath=path, channel=ch, frame_start=start_f - in_f)
    else:
        raise SystemExit(f"unknown track type '{kind}'")
    place(st, start_f, in_f, dur_f)

    if kind in ("movie", "image"):
        sc = float(spec.get("scale", 1.0) or 1.0)
        if sc != 1.0:
            st.transform.scale_x = st.transform.scale_y = sc
        pos = spec.get("pos") or [0, 0]
        if list(pos) != [0, 0]:
            st.transform.offset_x = float(pos[0]) * scene.render.resolution_x
            st.transform.offset_y = float(pos[1]) * scene.render.resolution_y
        rot = float(spec.get("rot", 0.0) or 0.0)
        if rot:
            st.transform.rotation = rot
        if spec.get("flip_x"):
            st.use_flip_x = True
        if spec.get("flip_y"):
            st.use_flip_y = True
        grade(st, spec)
        if spec.get("volume") is not None:
            st.volume = float(spec["volume"])
        st.blend_type = "ALPHA_OVER"
    elif kind == "sound":
        st.volume = float(spec.get("volume", 1.0))
        st.pan = float(spec.get("pan", 0.0))

    # fades: alpha for pictures, volume for audio
    fin, fout = float(spec.get("fade_in", 0) or 0), float(spec.get("fade_out", 0) or 0)
    if kind in ("movie", "image"):
        cur = float(spec.get("opacity", 1.0))
        st.blend_alpha = cur
        if fin:
            kf(st, "blend_alpha", [(start_f, 0.0), (start_f + F(fin, fps), cur)])
        if fout:
            e = st.left_handle + st.duration
            kf(st, "blend_alpha", [(e - F(fout, fps), cur), (e, 0.0)])
    else:
        vol = float(spec.get("volume", 1.0))
        if fin:
            kf(st, "volume", [(start_f, 0.0), (start_f + F(fin, fps), vol)])
        if fout:
            e = st.left_handle + st.duration
            kf(st, "volume", [(e - F(fout, fps), vol), (e, 0.0)])
    return st


def build(cfg, base):
    scene = bpy.context.scene
    rx, ry = cfg.get("resolution", [1920, 1080])
    scene.render.resolution_x, scene.render.resolution_y = int(rx), int(ry)
    scene.render.resolution_percentage = 100
    scene.render.fps = int(cfg.get("fps", 30))
    scene.render.fps_base = 1.0
    scene.render.use_sequencer = True
    scene.render.use_compositing = False
    scene.view_settings.view_transform = "Standard"     # AgX would wash overlays out
    try:
        scene.sequencer_colorspace_settings.name = "sRGB"
    except Exception:
        pass

    coll = scene_strips(scene)
    for s in list(coll):
        coll.remove(s)

    fps = scene.render.fps
    report = {"strips": [], "warnings": []}
    end = 0
    for i, spec in enumerate(cfg.get("tracks", [])):
        st = build_track(scene, spec, i, fps, base)
        end = max(end, st.left_handle + st.duration)
        report["strips"].append({"name": st.name, "type": st.type, "channel": st.channel,
                                 "start": st.left_handle, "frames": st.duration})

    for xf in cfg.get("crossfades", []):
        a, b = coll.get(xf["a"]), coll.get(xf["b"])
        if not a or not b:
            raise SystemExit(f"crossfade: missing strip '{xf.get('a')}'/'{xf.get('b')}'")
        d = max(1, F(xf.get("dur", 0.5), fps))
        if a.left_handle + a.duration <= b.left_handle:      # butt-joined: create the overlap
            b.left_handle = a.left_handle + a.duration - d
        f0 = b.left_handle
        b.blend_type = "ALPHA_OVER"
        kf(b, "blend_alpha", [(f0, 0.0), (f0 + d, 1.0)])
        report["crossfades"] = report.get("crossfades", []) + [
            {"a": a.name, "b": b.name, "from": f0, "frames": d}]

    scene.frame_start = 1
    scene.frame_end = F(cfg["end"], fps) if cfg.get("end") else int(end)
    report["frames"] = [scene.frame_start, scene.frame_end]
    report["duration_s"] = round((scene.frame_end - scene.frame_start + 1) / fps, 3)
    return scene, report


def setup_output(scene, out_path, cfg):
    ren = scene.render
    # Blender 5.x: media_type gates the file_format enum — VIDEO must be set first,
    # otherwise 'FFMPEG' is rejected ("enum FFMPEG not found").
    if hasattr(ren.image_settings, "media_type"):
        ren.image_settings.media_type = "VIDEO"
    ren.image_settings.file_format = "FFMPEG"
    ff = ren.ffmpeg
    ff.format = cfg.get("container", "MPEG4")
    ff.codec = cfg.get("codec", "H264")
    ff.constant_rate_factor = str(cfg.get("quality", "HIGH"))
    ff.ffmpeg_preset = str(cfg.get("preset", "GOOD"))
    ff.audio_codec = "AAC"
    ff.audio_bitrate = int(cfg.get("audio_bitrate", 192))
    ff.audio_channels = "STEREO"
    ren.filepath = out_path
    ren.use_file_extension = True


def main():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    if not argv:
        raise SystemExit("usage: blender -b -P vse_edit.py -- edl.json [--still SEC] [--no-render]")
    edl = argv[0]
    still = float(argv[argv.index("--still") + 1]) if "--still" in argv else None
    do_render = "--no-render" not in argv
    base = os.path.dirname(os.path.abspath(edl))
    with open(edl, encoding="utf-8") as fh:
        cfg = json.load(fh)

    scene, report = build(cfg, base)
    out = resolve(base, cfg.get("out", "out/edit.mp4"))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    setup_output(scene, out, cfg)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(base, cfg.get("save_as", "edit.blend")))

    if still is not None:
        fr = F(still, scene.render.fps) + 1
        scene.frame_set(fr)
        if hasattr(scene.render.image_settings, "media_type"):
            scene.render.image_settings.media_type = "IMAGE"
        scene.render.image_settings.file_format = "PNG"
        png = os.path.join(base, "qc", f"frame_{fr:05d}.png")
        os.makedirs(os.path.dirname(png), exist_ok=True)
        scene.render.filepath = png
        bpy.ops.render.render(write_still=True)
        print("STILL:", png)
    elif do_render:
        bpy.ops.render.render(animation=True)

    print("OUTPUT:", out)
    print("REPORT:", json.dumps(report))


if __name__ == "__main__":
    main()
