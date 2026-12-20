# Verified VSE API surface — Blender 5.3.1

Captured with `blender -b --factory-startup --python probe.py` on this machine. Use it when
`vse_edit.py` is not enough and you need to write your own `bpy` code.

## Scene / sequence editor

```python
scene = bpy.context.scene
scene.sequence_editor_create()          # works headless
se = scene.sequence_editor
se.strips          # THE collection (4.4+); `se.sequences` no longer exists
se.strips_all      # includes strips inside meta-strips
se.proxy_dir, se.proxy_storage, se.use_prefetch, se.use_cache_raw/final
```

Collection methods: `new_clip, new_effect, new_image, new_mask, new_meta, new_movie,
new_scene, new_sound`. Signatures:

```python
new_movie(name=, filepath=, channel=, frame_start=, fit_method=, stream=, sequence=)
new_image(name=, filepath=, channel=, frame_start=, ...)          # default length = 1 frame!
new_sound(name=, filepath=, channel=, frame_start=, ...)
new_effect(name=, type=, channel=, frame_start=, length=, input1=, input2=, sequence=)
```

`new_effect` keyword names are **`input1`/`input2`** (not `input_1`). Effect types include
`CROSS, TEXT, COLOR, ADJUSTMENT, SPEED, TRANSFORM, WIPE, GLOW, COMPOSITE`.

## Strip properties (MovieStrip)

Placement / timing (5.x live names):

| prop | meaning |
|---|---|
| `left_handle`, `right_handle` | visible start/end **on the timeline, absolute frames** |
| `duration` | visible length in frames |
| `content_start`, `content_end`, `content_duration` | source range available |
| `content_trim_start`, `content_trim_end` | trim counters |
| `left_handle_offset`, `right_handle_offset` | frames skipped at head/tail |
| `frame_offset_start`, `frame_offset_end` | classic source trim; assignment **shifts the start** (`start = frame_start + offset`) |

Deprecated (still functional, warn "removed in 6.0"): `frame_start`, `frame_final_start`,
`frame_final_end`, `frame_final_duration`, `frame_duration`.

Look / mix: `blend_type` (e.g. `ALPHA_OVER`, `ADD`, `MULTIPLY`), `blend_alpha`, `color_multiply`,
`color_saturation`, `alpha_mode`, `multiply_alpha`, `use_flip_x/y`, `strobe`, `use_reverse_frames`,
`modifiers`, `transform`, `crop`, `proxy`, `use_proxy`, `retiming_keys`, `colorspace_settings`.

`strip.transform`: `offset_x, offset_y, scale_x, scale_y, rotation, origin, filter` — offsets are
**pixels relative to centre**.

SoundStrip: `volume, pan, pitch_correction`. ImageStrip/MovieStrip: `volume` exists too (audio of
the clip).

TextStrip: `text, font, font_size, color, location, alignment_x, anchor_x, anchor_y,
use_shadow, shadow_color, shadow_blur, shadow_offset, use_outline, outline_color,
box_color, box_margin, box_roundness, wrap_width, use_bold, use_italic, line_distance`.

- `alignment_x` enum: `LEFT, CENTER, RIGHT` (`align_x` does **not** exist)
- `anchor_x`: `LEFT, CENTER, RIGHT`; `anchor_y`: `TOP, CENTER, BOTTOM`
- `location` default `(0.5, 0.5)`, normalised screen space
- `font_size` range 0..2000, default 60

## Strip modifiers

`strip.modifiers.new(name=, type=)`; types include `BRIGHT_CONTRAST` (props `bright`, `contrast`),
`CURVES`, `HUE_SATURATION`, `COLOR_BALANCE`, `WHITE_BALANCE`, `TONEMAP`, `MASK`.
(Introspect with `strip.modifiers.bl_rna.functions['new'].parameters['type'].enum_items`.)

## Keyframes (Blender 5 slotted actions)

```python
strip.blend_alpha = 0.0; strip.keyframe_insert('blend_alpha', frame=1)
strip.blend_alpha = 1.0; strip.keyframe_insert('blend_alpha', frame=20)
act = scene.animation_data.action                       # <- AnimationData lives on the SCENE
for layer in act.layers:                               # 5.x: layers -> strips -> channelbags
    for s in layer.strips:
        for cb in s.channelbags:
            for fc in cb.fcurves:                      # fc.data_path like
                fc.data_path                               # sequence_editor.strips_all["name"].blend_alpha
                for kp in fc.keyframe_points:
                    kp.interpolation = 'LINEAR'
```

`act.fcurves` does **not** exist on 5.x actions. `preferences.edit.keyframe_new_interpolation_type`
is ignored in background mode.

## Render / output

```python
ren = scene.render
ren.use_sequencer = True          # must be True or the VSE is skipped
ren.use_compositing = False
scene.view_settings.view_transform = 'Standard'      # AgX washes overlays out
scene.sequencer_colorspace_settings.name = 'sRGB'
ren.resolution_x/y, ren.resolution_percentage, ren.fps, ren.fps_base = 1.0

ren.image_settings.media_type = 'VIDEO'              # REQUIRED before FFMPEG on 5.x
ren.image_settings.file_format = 'FFMPEG'
ren.ffmpeg.format = 'MPEG4'        # MPEG4 MKV WEBM AVI DV FLASH MPEG1 MPEG2 OGG QUICKTIME
ren.ffmpeg.codec = 'H264'          # NONE AV1 H264 H265 WEBM DNXHD DV FFV1 FLASH HUFFYUV
                                   # MPEG1 MPEG2 MPEG4 PNG PRORES QTRLE THEORA
ren.ffmpeg.constant_rate_factor = 'HIGH'   # NONE LOSSLESS PERC_LOSSLESS HIGH MEDIUM LOW VERYLOW LOWEST CUSTOM
ren.ffmpeg.ffmpeg_preset = 'GOOD'  # BEST GOOD REALTIME
ren.ffmpeg.audio_codec = 'AAC'     # NONE AAC AC3 FLAC MP2 MP3 OPUS PCM VORBIS
ren.ffmpeg.audio_bitrate = 192
ren.ffmpeg.audio_channels = 'STEREO'
ren.filepath = out_path            # no %%04d for video; Blender appends the extension

bpy.ops.render.render(animation=True)        # encodes the whole timeline
bpy.ops.render.render(write_still=True)      # with image_settings.media_type='IMAGE', PNG
```

`scene.frame_start = 1`, `scene.frame_end = fps * duration_s`. Stills: set `media_type='IMAGE'`
and `file_format='PNG'` **before** rendering, and remember to switch back for video.

## Rendering fast drafts

`bpy.ops.render.opengl(animation=True, sequencer=True, view_context=False)` exists but needs a
GPU/GL context; in `-b` it is unreliable. For draft previews prefer rendering a lower
`resolution_percentage` (e.g. 50) with `quality='LOW'` — deterministic and headless-safe.

## Failure modes seen on this box

| error | cause | fix |
|---|---|---|
| `enum "FFMPEG" not found in ('AVIF','JPEG',…)` | media_type still IMAGE | set `image_settings.media_type='VIDEO'` first |
| `AttributeError: 'Action' object has no attribute 'fcurves'` | 5.x slotted actions | walk `layers→strips→channelbags` |
| `Error: Effect takes 2 input strips` | built CROSS without inputs | `new_effect(..., input1=a, input2=b)` |
| strip silently on the wrong channel | channel already occupied | read back `strip.channel`, assign distinct channels |
| title/overlay looks grey | AgX view transform | `view_transform='Standard'` |
| Persian text renders as isolated letters | Blender has no complex shaping | bake a PNG with `bake_title.py` |
| overlay PNG invisible in the VSE | PNG has alpha=0 (libass output) | use `bake_title.py` (drawtext keeps alpha) |
