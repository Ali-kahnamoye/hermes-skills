# EDL schema (vse_edit.py)

All times are **seconds** (floats allowed). `vse_edit.py` converts to frames with
`round(sec*fps)`. Paths are relative to the EDL file's directory unless absolute.

## Top level

| key | default | meaning |
|---|---|---|
| `resolution` | `[1920,1080]` | output size in pixels |
| `fps` | `30` | project frame rate (integer) |
| `out` | `out/edit.mp4` | output path; `.mp4` = MPEG4/H.264/AAC |
| `quality` | `HIGH` | `NONE,LOSSLESS,PERC_LOSSLESS,HIGH,MEDIUM,LOW,VERYLOW,LOWEST,CUSTOM` |
| `preset` | `GOOD` | `BEST,GOOD,REALTIME` (x264 speed/size) |
| `container` | `MPEG4` | `MPEG4,MKV,WEBM,QUICKTIME,AVI` |
| `codec` | `H264` | `H264,H265,AV1,PRORES,FFV1,…` (see references/vse-api-5x.md) |
| `audio_bitrate` | `192` | kbps AAC |
| `end` | last strip end | timeline length in seconds |
| `save_as` | `edit.blend` | project saved next to the EDL |
| `tracks` | `[]` | the strips, order = creation order |
| `crossfades` | `[]` | `{"a":name,"b":name,"dur":0.5}` |

## Track (strip) fields

`type` may be omitted — it is inferred from the extension (`.mp4/.mov/.mkv…` → clip,
`.png/.jpg…` → image, `.wav/.mp3/.m4a…` → sound).

| field | applies to | meaning |
|---|---|---|
| `type` | all | `clip` \| `image` \| `text` \| `sound` \| `color` |
| `name` | all | strip name — **required** if you reference it in `crossfades` |
| `media` | clip/image/sound | relative or absolute file path |
| `start` | all | timeline position, seconds (0 = first frame) |
| `in` | clip/image/sound | source in-point (skip media head) |
| `dur` / `out` | all | timeline length in seconds (`out` = source out-point for media) |
| `channel` | all | VSE channel; **higher = in front**; default 1 (video), 6 text, 9 sound |
| `opacity` | clip/image | 0..1 constant alpha |
| `fade_in` / `fade_out` | all | seconds; alpha ramp for pictures, volume ramp for audio |
| `scale` | clip/image | multiplier on the strip's native size |
| `pos` | clip/image | `[x,y]` **offset from centre in frame units** (see below) |
| `rot` | clip/image | rotation, radians |
| `flip_x` / `flip_y` | clip/image | mirror flags |
| `bright` / `contrast` | clip/image | Bright/Contrast strip modifier (−1..1-ish) |
| `volume` / `pan` | sound, clip | 0..1 / −1(left)..1(right) |
| `text`,`size`,`color`,`pos`,`align`,`shadow`,`outline`,`font`,`wrap` | text | see below |

### Coordinates — the one thing people get wrong

- **clip/image `pos` is an OFFSET from the centre**, in units of frame width/height.
  `pos=[0,0]` = centred. `pos=[0.5,0]` pushes the strip half a frame to the **right** (its centre
  now sits at the frame's right edge). Useful range is roughly −0.5..0.5; corners are ±0.3…±0.4
  for a scaled-down inset. Positive y = **up**.
- **text `pos` is NOT an offset** — it is normalised screen space, `[0..1]` with `[0.5,0.5]` the
  centre and `[0.5,0.12]` near the bottom. Mixed coordinate systems are a Blender API quirk
  (`transform.offset_*` vs `location`); `vse_edit.py` converts for you, do not "fix" it.

## Crossfades

Two ways, both supported:

1. `crossfades` in the EDL (default, deterministic): the higher-channel strip gets an
   `ALPHA_OVER` ramp `0 → 1` over `dur` from its first frame. If the two strips are butt-joined
   the B strip is pulled earlier so they overlap.
2. Blender's `CROSS` effect strip — needs both strips as inputs and its length follows their
   overlap; use it if the user explicitly wants gamma-cross behaviour.

## Worked example (the demo project, verified 9/9 QC checks)

```json
{
  "resolution": [1280, 720], "fps": 30, "out": "out/test_edit.mp4", "end": 10.0,
  "tracks": [
    {"name": "clipA", "type": "clip", "media": "media/a.mp4", "start": 0.0, "in": 0.0, "dur": 4.0, "channel": 1},
    {"name": "clipB", "type": "clip", "media": "media/b.mp4", "start": 3.5, "in": 0.0, "dur": 4.0, "channel": 1},
    {"name": "clipC", "type": "clip", "media": "media/a.mp4", "start": 7.0, "in": 1.0, "dur": 2.5, "channel": 1},
    {"name": "pip", "type": "clip", "media": "media/b.mp4", "start": 0.0, "in": 0.5, "dur": 3.0,
     "channel": 2, "scale": 0.35, "pos": [0.3, 0.32], "fade_in": 0.3, "bright": 0.1, "contrast": 0.2},
    {"name": "logo", "type": "image", "media": "media/logo.png", "start": 8.5, "dur": 1.5,
     "channel": 6, "scale": 0.6, "pos": [-0.32, -0.35]},
    {"name": "fa_title", "type": "image", "media": "media/fa_title3.png", "start": 0.5, "dur": 2.5,
     "channel": 7, "pos": [0.0, -0.35], "fade_in": 0.3, "fade_out": 0.3},
    {"name": "caption", "type": "text", "text": "BLENDER VSE TEST", "start": 4.5, "dur": 2.5,
     "channel": 8, "size": 46, "color": [1.0, 0.85, 0.2, 1.0], "pos": [0.5, 0.12], "align": "CENTER", "shadow": true},
    {"name": "music", "type": "sound", "media": "media/tone.m4a", "start": 0.0, "dur": 10.0,
     "channel": 9, "volume": 0.5, "fade_in": 0.5, "fade_out": 1.5},
    {"name": "blk", "type": "color", "start": 9.4, "dur": 0.6, "channel": 10, "color": [0.0, 0.0, 0.0]}
  ],
  "crossfades": [{"a": "clipA", "b": "clipB", "dur": 0.5}]
}
```

Live copy with media: `C:\Users\nightmare`\Videos\Blender-Projects\demo`.

Note what this exercises: butt cut, 0.5 s alpha crossfade, source in-point (clipC), scaled +
positioned PIP with a colour modifier, alpha-faded PNG title with Persian text, native text strip,
music with fade in/out, and a colour strip fading the picture to black at the end.

## Text strip extras

| field | meaning |
|---|---|
| `size` | `font_size` (px at project resolution) |
| `color` | `[r,g,b]` or `[r,g,b,a]` 0..1 |
| `pos` | normalised screen `[x,y]`, 0.5/0.5 = centre |
| `align` | `LEFT,CENTER,RIGHT` → `alignment_x` |
| `anchor_x/anchor_y` | `LEFT,CENTER,RIGHT` and `TOP,CENTER,BOTTOM` (pivot inside the text block) |
| `shadow` | `use_shadow` + `shadow_color`, `shadow_blur` |
| `outline` | `use_outline` + `outline_color` |
| `font` | path to a `.ttf/.otf` (`bpy.data.fonts.load`) |
| `wrap` | `wrap_width` in pixels |

**Latin/ASCII only.** For Persian/Arabic/RTL text use `bake_title.py` → PNG → `image` track.
