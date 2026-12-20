---
name: blender-video-editing
description: "Use when producing or editing video with Blender's VSE."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [windows, linux, macos]
metadata:
  hermes:
    tags: [blender, video, vse, editing, bpy, headless, ffmpeg, titles, persian]
    related_skills: [video-editing, reels-video-editing, pro-video-director, hyperframes]
---

# Blender video editing (VSE), headless first

Blender's Video Sequence Editor is a full NLE inside `bpy`. Everything below is verified on
**Blender 5.3.1** (portable zip, Windows) with real renders — not from docs.

The point of this skill: turn an *edit description* into a rendered MP4 **and** a `.blend` the
user can open and tweak, without ever clicking in the GUI.

## When to use

- user asks for a video built from clips / stills / music, or an edit of footage they have
- overlays are needed: title cards, logos, picture-in-picture, lower thirds, colour fills,
  crossfades, fades to black, burned subtitles
- the user wants Blender specifically, or wants a `.blend` project they can continue in the GUI
- slideshow / promo / reel assembled from mixed media at a fixed resolution+fps

**Not this skill:** pure cuts, concatenation, format conversion, subtitle-only burn → use
ffmpeg directly (10× faster). 3D animation/rendering → plain Blender automation.

## Installed environment (this machine, verified)

| What | Where |
|---|---|
| Blender 5.3.1 (portable, no admin) | `E:\apps\blender-5.3.1-windows-x64\blender.exe` |
| Shortcuts | Desktop + Start Menu → "Blender 5.3.1" |
| ffmpeg 9.0.1 (libharfbuzz, libfribidi, libass) | `~/AppData/Local/hermes/tools/ffmpeg-9.0.1-win32-x64/bin/ffmpeg` |
| Demo project (edl.json + media + edit.blend + render) | `C:\Users\<user>\Videos\Blender-Projects\demo` |

## Three-step workflow

```bash
# 1. project dir:  media/  +  edl.json   (all times in SECONDS)
# 2. build + render (headless, never needs a display)
"E:/apps/blender-5.3.1-windows-x64/blender.exe" -b --factory-startup \
   -P <skill>/scripts/vse_edit.py -- edl.json
# 3. verify the actual file, then deliver  MEDIA:<abs path>
python3 <skill>/scripts/qc_video.py out/final.mp4
```

Minimal EDL:

```json
{"resolution": [1920, 1080], "fps": 30, "out": "out/final.mp4", "end": 8.0,
 "tracks": [
   {"type": "clip",  "media": "media/a.mp4", "start": 0.0, "dur": 4.0, "channel": 1},
   {"type": "image", "media": "media/title.png", "start": 0.5, "dur": 3.0, "channel": 6,
    "pos": [0, -0.35], "fade_in": 0.3, "fade_out": 0.3},
   {"type": "text",  "text": "MAIN TITLE", "start": 1.0, "dur": 3.0, "channel": 7,
    "size": 64, "color": [1,1,1,1], "pos": [0.5, 0.82], "shadow": true},
   {"type": "sound", "media": "media/music.m4a", "start": 0.0, "dur": 8.0, "channel": 9,
    "volume": 0.6, "fade_in": 0.5, "fade_out": 1.5}
 ],
 "crossfades": [{"a": "clipA", "b": "clipB", "dur": 0.5}]}
```

Full schema, coordinate rules and a complete worked example: `references/edl-schema.md`.

## Hard-won API rules (Blender 5.3) — do not rediscover these

1. **`media_type` first.** `render.image_settings.file_format = "FFMPEG"` raises
   `enum "FFMPEG" not found` unless you set
   `render.image_settings.media_type = "VIDEO"` before it. For stills set `media_type = "IMAGE"`
   then `"PNG"`. (5.x change; every 4.x tutorial gets this wrong.)
2. **`se.strips`, not `se.sequences`** — `sequences` was removed in 4.4.
3. **Placement recipe** (timeline frame `F`, source in-point `h`, length `D`):
   `new_movie(..., frame_start=F-h)` → `strip.left_handle_offset = h` → `strip.right_handle = F+D`.
   Setting `left_handle` afterwards **resets** the head trim, so never position with it.
   (`frame_offset_start` does the same thing but is deprecated for 6.0 — the script prefers
   `left_handle_offset` with a `frame_offset_start` fallback.)
4. **Deprecated but still working**: `frame_final_start/duration/end`, `frame_start`,
   `frame_duration` (warn "removed in 6.0"). Live API: `left_handle`, `right_handle`, `duration`,
   `content_start/end/duration`, `content_trim_start/end`. Write new code against the new names.
5. **Channels auto-bump.** Requesting an occupied channel silently moves the strip up one.
   Overlapping tracks therefore need explicit, distinct channels — read back `strip.channel`.
6. **Length is not clamped to the media.** Asking for 400 frames from a 120-frame clip gives a
   400-frame strip that holds/repeats. `vse_edit.py` warns; treat warnings as errors.
7. **Blend/opacity = keyframed `strip.blend_alpha`** with `blend_type='ALPHA_OVER'`.
   Keyframes land in `scene.animation_data.action` → `layers[].strips[].channelbags[].fcurves`
   (5.x slotted actions). `preferences.edit.keyframe_new_interpolation_type` has **no effect**
   in background mode — set `kp.interpolation='LINEAR'` on the fcurves yourself.
8. **`view_transform` must be `Standard`.** AgX (the 5.x default) desaturates overlays and
   makes white titles look grey. `scene.sequencer_colorspace_settings.name = 'sRGB'` too.
9. **`render.use_sequencer = True`** and **`render.use_compositing = False`**, or the sequencer
   is bypassed / the compositor adds a pass you did not ask for.
10. **Text strips:** `alignment_x` (not `align_x`), `anchor_x/anchor_y`, `location` in 0..1 screen
    space (0.5/0.5 = centre), `font_size`, `use_shadow`+`shadow_color`/`shadow_blur`,
    `use_outline`+`outline_color`. Persian/Arabic **does not shape** here — see below.
11. **Colour strips** take a 3-tuple (`st.color = (r,g,b)`); a 4-tuple is rejected.
12. **Modifier names differ from intuition:** `BRIGHT_CONTRAST` exposes `bright` and `contrast`
    (no `brightness`). Attach per strip via `strip.modifiers.new(name=..., type='BRIGHT_CONTRAST')`.
13. **CROSS effect strips need inputs:** `strips.new_effect(type='CROSS', input1=a, input2=b)`;
    the effect's length follows the input overlap — but a CROSS strip on an upper channel can render
    as a black overlay showing only one input. Crossfades via alpha ramps (the default in
    `vse_edit.py`) are deterministic: `blend_type='ALPHA_OVER'`, keyframe `strip.blend_alpha` 0→1
    over 8–12 frames, and extend the previous strip by the same overlap (`frame_final_duration`)
    so no gap opens.
15. **The compositor moved in 5.x.** `scene.node_tree` no longer exists: create a
    `CompositorNodeTree` node group, assign it to `scene.compositing_node_group`, add an interface
    OUTPUT socket named `Image`, and terminate in `NodeGroupOutput` (`CompositorNodeComposite` is
    6.0-only). Glare parameters are *inputs*, not properties: set `Type` ('Fog Glow'), `Quality`,
    `Threshold`, `Strength`, `Size` through `node.inputs[...]`.
16. **Mask/clip props on text strips:** `alignment_x`, `anchor_x/anchor_y`, `location` (normalised,
    origin bottom-left). Keyframed actions: `action.fcurves` is gone in 5.x — iterate
    `layer.strips[].channelbags[].fcurves` (see `all_fcurves()` in `references/vse-api-5x.md`).
14. **`bpy.ops.sequencer.*` is unusable in `-b`.** No area context. Build through the data API.
18. **Multi-scene files render the wrong scene unless named.** `bpy.ops.render.render(animation=True)`
    renders the *context* scene; when the VSE lives in its own scene beside a 3D scene, call
    `bpy.ops.render.render(animation=True, scene=sc.name)` — in `-b` there is no window to switch context.

## Persian / Arabic text (this user is Persian — always relevant)

Blender's text (3D and VSE) has **no complex-text shaping**: the same string measured 396 px
in Blender vs 283 px shaped by ffmpeg/harfbuzz, i.e. isolated letter forms in the wrong order.
So:

- **Never put Persian in a Blender text strip.** Bake it to a transparent PNG and use an image
  strip instead:
  ```bash
  python3 <skill>/scripts/bake_title.py --text "سلام دنیا" --font "Segoe UI" --size 64 \
     --out media/title_fa.png --width 1280 --height 200 --valign center --border 3
  ```
  drawtext (not the `subtitles` filter) is mandatory here: libass hands back **alpha = 0
  everywhere** (verified with Blender's own image loader), so a libass PNG is invisible in the
  VSE. `bake_title.py` uses drawtext, which keeps the alpha channel.
- Long-form Persian subtitles: `bake_title.py --subs movie.srt --in rendered.mp4 --out final.mp4`
  (libass is fine once you are burning into pixels; only PNG extraction needs drawtext).
- Keep baked title strips centred (`pos` x = 0) and let the PNG carry its own margins.

## QC loop — never ship an unverified render

`scripts/qc_video.py` is the pattern to copy: sample frames at known times with ffmpeg,
measure **regions** for expected colours, count expected text pixels, and read audio RMS with
`astats`. Hard rules:

- `astats` prints at **info** level — parsing it with `-v error` yields nothing. Use `-v info`.
- A render that "finished" is not a render that is right: check a crossfade midpoint mixes both
  sources, the title has ink, the fade-to-black is actually black, and audio exists.
- `vision_analyze` on an extracted frame is the fastest sanity check when the network allows;
  fall back to numeric region checks when it does not.
- The `.blend` must reopen: `blender -b edit.blend --python-expr "import bpy;print(len(bpy.context.scene.sequence_editor.strips))"`.

## Pitfalls measured on real renders

17. **Never round each strip start independently.** `vse_edit.py` converts seconds → frames with
    `round(s*fps)`; cumulative rounding between butt-joined cuts leaves single-frame black holes
    (measured: 20 strips, one black frame at 9.2 s, luma 2.5). Drive placement from a frame cursor
    (`start = frames_cursor/fps`, `frames_cursor += round(dur*fps)`) so every cut lands flush.
    Verify with a luma scan every 0.25–0.35 s instead of eyeballing the render.

## Performance notes (measured)

- 300 frames @1280×720 with synthetic sources: **~7 s** end to end (`HIGH` CRF, `GOOD` preset).
  Real footage is decode-bound — budget roughly real-time for 1080p H.264 on this laptop.
- 4K or long footage: pre-transcode proxies with ffmpeg (`-vf scale=1280:-2 -crf 28`) and point
  the EDL at the proxies; re-run the EDL against originals for the final.
- Single-frame QC without a full render: `... -- edl.json --still 3.5` writes `qc/frame_000106.png`.
- Skipping the render to just get the project: `--no-render` (still saves `edit.blend`).

## Deliverables to hand back

1. `out/<name>.mp4` (H.264 + AAC, exact `fps`/resolution from the EDL) → `MEDIA:abs/path`
2. `edit.blend` so the user can open the timeline and tweak it in the GUI
3. what was verified (QC line) and anything that could not be (`warnings` from the report)

## Files

| File | Purpose |
|---|---|
| `scripts/vse_edit.py` | EDL → strips → render. The engine; run it with `blender -b -P`. |
| `scripts/bake_title.py` | text → transparent PNG title (Persian-safe) / burn SRT-ASS. |
| `scripts/qc_video.py` | ffmpeg frame + audio verification, PASS/FAIL table. |
| `references/edl-schema.md` | full EDL schema, coordinate system, worked demo. |
| `references/vse-api-5x.md` | raw introspected API surface, enums, deprecations. |
