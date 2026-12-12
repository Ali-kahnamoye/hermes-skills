# ffmpeg motion, shot renders, and transition math

Everything here was exercised on a Windows/MSYS host with ffmpeg 9 and Pillow 13.

## 1. Probe: rotation is a separate stream property

```bash
ffprobe -v error -select_streams v:0 \
  -show_entries stream=width,height:stream_side_data=rotation \
  -of default=noprint_wrappers=1 input.mp4
```

`width=1920 height=1080 rotation=-90` means the *displayed* frame is 1080x1920 portrait. Phone footage stored landscape-with-rotation is extremely common. Treat the displayed aspect as `height:width` when rotation is ±90.

## 2. Why not a single filter graph

`crop`'s `w`/`h` expressions are evaluated **once**, so any `t`-dependent size fails:

```
[Parsed_crop_0] Error when evaluating the expression 'iw/((2.37+...)*16/9)'
Failed to configure input pad on Parsed_crop_0
```

Only `x`/`y` are per-frame. Therefore:

- **Stills** -> render per-frame in PIL and pipe `rawvideo` into ffmpeg. Sub-pixel zoom+pan in one call:
  ```python
  w = (IH * 9/16) / z      # z = 1.0 gives the widest 9:16 window of a 3:4 source
  h = IH / z
  x0 = (IW - w) * cx ; y0 = (IH - h) * cy
  frame = im.resize((1080, 1920), Image.LANCZOS, box=(x0, y0, x0+w, y0+h))
  ```
  `Image.resize(..., box=)` does crop + resample in one step, with float boxes, so motion is smooth with no jitter. Cost ~20-40 ms/frame at 1080p output.
- **Video** -> `zoompan` (source already in the output aspect):
  ```
  scale=2160:3840:flags=lanczos,
  zoompan=z='(z0+(z1-z0)*(on/N)*(on/N)*(3-2*on/N))'
          :x='(iw-iw/zoom)*cx':y='(ih-ih/zoom)*cy'
          :d=1:s=1080x1920:fps=30
  ```
  Use `on` (output frame index), not `t`. The 2x pre-scale is what keeps integer rounding from showing as jitter.

Intermediate shot encodes: `-c:v libx264 -preset medium -crf 14 -pix_fmt yuv420p -an`, one file per shot, named by timeline id so re-runs skip finished shots.

## 3. Transition overlap model

Shot durations are authored so that transitions straddle the beat:

```
t_start(i) = beat_i * spb - T_in/2
t_end(i)   = (beat_i + beats_i) * spb + T_out/2
```

where `T_in` is this shot's incoming transition length and `T_out` the next one's. Total duration stays exactly `beats * spb`, so the video and a track cut at the same beat count end together. During a transition both shots advance naturally (real overlap, not a freeze), and `p = (t - t_start(B)) / T`.

## 4. FX formulas (numpy on float32 RGB, 1920x1080 slices)

- **cut** — return B.
- **dissolve** — `A*(1-e) + B*e`, `e = smoothstep(p)`.
- **flash** — base = A for `p<0.5` else B; `w = sin(pi*p)**0.7`; `base*(1-0.88w) + white*0.88w`. Warm variant tints the flash `(255, 237, 210)` for a light-leak instead of a cold strobe.
- **light-leak** — flash with `w = sin(pi*p)**1.2`, warm colour multiplied by a left-to-right gradient, mixed at 0.75.
- **whip (horizontal)** — box-blur both sides by `16 + 44*sin(pi*p)**0.5`, then tile: `cut = int(e*W)`; `out[:, :W-cut] = A[:, cut:]`, `out[:, W-cut:] = B[:, :cut]`. Mirror for the opposite direction; swap axes for a vertical whip.
- **glitch** — pick base by side, `k = sin(pi*p)`; `k<0.12` -> plain cut. Else roll R by `+14k` and B by `-14k` on the x-axis, then displace random 12-90 px row bands by `±90k` with ~35% probability.
- **blur dissolve** — both sides box-blurred by `30*sin(pi*p)`, then crossfaded. Box blur via `np.cumsum` along the axis (subtract two shifted cumsums) is fast enough for 1080p per frame.
- **luma wipe** — mask `m = clip((e*(1+2s)-s - field)/s, 0, 1)` with `field = 0.55*x + 0.45*y` and softness `s=0.16`.
- **punch-in** — bake into the shot, not the transition: `z *= 1 + k*exp(-t*7.5)`, `k ≈ 0.05-0.10`.

## 5. Compositor shape

One ffmpeg decoder per shot (`-f rawvideo -pix_fmt rgb24 -`), read strictly forward, at most two open at a time; write composited frames into a single encoder's stdin. Use the pipe for the *only* lossy pass: apply grade, bloom, vignette and grain as a `-vf` chain on the encoder side rather than pre-rendering them.

Final encode: `-c:v libx264 -preset slow -crf 18 -profile:v high -level 4.2 -pix_fmt yuv420p -movflags +faststart`, `-c:a aac -b:a 192k -ar 48000 -shortest`.

## 6. VLM QC trap

A 4-up tile of frames at 300 px wide will be reported as "four identical frames, no zoom is visible" even when the zoom is 16%. Confirm motion numerically:

```python
np.abs(frame0.astype(np.int16) - frame_last.astype(np.int16)).mean()   # >5 means it moved
```

Then look at full-resolution crops for framing and sharpness.
