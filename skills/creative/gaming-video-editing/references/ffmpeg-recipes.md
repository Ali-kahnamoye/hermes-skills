# Verified ffmpeg recipes

All chains below were rendered on this host (ffmpeg 9.0.1, Windows). Path rules: native `C:/...`
paths for ffmpeg; never pass a bare `/c/...` path to a native binary; never put a backtick or colon
inside a filtergraph string (`ass=`, `drawtext=`).

## Beat-exact shot (the `shot` subcommand)

```
trim=start={in}:duration={beats*beat*speed},setpts=(PTS-STARTPTS)/{speed},
crop=trunc(iw/{punch}/2)*2:trunc(ih/{punch}/2)*2:
     x='(iw-ow)/2+{shake}*exp(-7*t)*sin(53*t)':
     y='(ih-oh)/2+{shake}*exp(-7*t)*cos(47*t)',
scale={w}:{h}:flags=lanczos,setsar=1,fps={fps},
fade=t=in:st=0:d={flash}:color=white,format=yuv420p
```

- `-t beats*60/bpm` on the output, `-c:v libx264 -crf 19 -pix_fmt yuv420p`.
- **`PTS-STARTPTS` is mandatory** after `trim`; without it `-t` sees the source timestamps and the
  output is a 356-byte empty file with exit 0.
- Shake amplitude decays (`exp(-7*t)`) — constant shake looks like a broken stabiliser.
- Punch crop then scale back to output size = zoom. Crop `w/h` cannot animate; use a static punch and
  animate x/y, or `zoompan` for a slow push (see below).

## Slow keyframed push-in (whole clip)

```
scale=1188:2112:flags=lanczos,crop=1080:1920,
zoompan=z='1+0.09*on/(fps*3)':x='iw/2-(iw/zoom)/2':y='ih/2-(ih/zoom)/2':
        d=1:s=1080x1920:fps=60
```

`zoompan` starts at 1 and ramps +9 % over 3 s. Keep the rate low; `zoompan` jitters on gameplay.

## Vertical 9:16 panel from landscape (reuse from `reels-video-editing`)

```
[0:v]split=3[fg0][bg0][gl0];
[fg0]scale=1080:608[fg];
[bg0]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,
     gblur=sigma=32,eq=brightness=-0.24:saturation=1.1:contrast=1.08[bg];
[gl0]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,
     gblur=sigma=24,eq=brightness=0.05[glow];
[bg][glow]blend=all_mode=screen:all_opacity=0.16[l1];
[l1][fg]overlay=0:656,format=yuv420p[v]
```

Keeps the whole 16:9 frame (no centre-crop that throws the action away).

Compositing the **finished** 16:9 master into 9:16 (twice as fast as compositing every shot):

```
[0:v]split=2[bgs][fgs];
[bgs]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,
     gblur=sigma=26,eq=brightness=-0.18:saturation=0.9[bgl];
[fgs]scale=1080:608:flags=lanczos,setsar=1[fgl];
[bgl][fgl]overlay=0:620,setsar=1[lay];
[lay]drawtext=...,format=yuv420p[v]
```

Cards rendered at the 16:9 canvas get shrunk into the panel by this route; either accept it or render
format-specific cards and splice them in at the ends.

## Beat-locked montage builder (end-to-end, verified on a 2 h VOD)

A shot plan whose cut lengths are *derived* from the beat instead of hoped for:

```python
out_beats = max(2, round(src_dur / target_speed / BEAT))   # BEAT = 60/BPM
out_dur   = out_beats * BEAT
speed     = src_dur / out_dur                              # actual speed, near target_speed
```

Then render each shot with `-t out_dur` and assert the probe equals it (±1 frame). The audio bed is
generated **from the same boundary list**, so every cut has a cue to land on, and the music needs no
tempo fits later.

Per-shot render (video + its own audio, so the concat can carry sound):

```
-ss {src} -t {src_dur+0.3} -i SRC -map 0:v -map 0:a \
-vf "setpts=(PTS-STARTPTS)/{speed},fps=60,crop=...,scale=1920:1080:flags=lanczos,setsar=1,<grade>" \
-af "atempo={speed},volume={0|1},aformat=sample_rates=48000:channel_layouts=stereo"
```

- One `-i` for both `-map 0:v` and `-map 0:a`; a second `-i SRC` for the audio starts at 0 s and desyncs.
- `atempo` accepts 0.5–2.0; a 0.545× slow-mo shot is inside the range.
- **Mute the source on slow-mo shots** (`volume=0`): stretched caster/game audio sounds drunk. Let the
  music + an impact/riser carry that beat instead.

Concat with audio — **label both outputs** or ffmpeg dies with
`Output with label 'a' does not exist in any defined filter graph`:

```
[0:v][0:a][1:v][1:a]...concat=n=N:v=1:a=1[cv][ca];
[cv]setpts=N/(60*TB),fps=60,vignette=angle=PI/6.5,noise=alls=3:allf=t,format=yuv420p[v];
[ca]aformat=sample_rates=48000:channel_layouts=stereo[a]
```

Stages worth making resumable (`--skip-shots`, `--skip-base`): shots → concat → audio → captions →
mux. A build that dies in the caption pass should not re-render 44 shots.

## Broadcast / caster audio: normalize, then duck (numpy)

A spectator VOD's audio is often ~-35 dBFS RMS. Normalize it before mixing or the voice vanishes:

```python
rms  = sqrt(mean(game**2)); gain = clip(0.075 / rms, 0.5, 12)   # target ≈ -22 dBFS RMS
game = game * gain
```

Sidechain ducking without ffmpeg (fast, works on the mixed bed):

```python
blk = int(0.01*SR); env = |side|.max(axis=1 over blocks)      # 10 ms blocks, 9300 iterations for 93 s
rel = exp(-blk/SR / 0.28)                                     # 280 ms release
for each block: cur = v if v > cur else cur*rel
music *= 1 - amount * clip(env/peak*1.6, 0, 1)                 # amount ≈ 0.6
```

Verify the SFX actually landed: measure RMS 0.35 s at each kill/cut vs the 0.9 s before it — expect
+1 to +7 dB. A mix that reads flat at the cues has the SFX on the wrong bus.

## PiP facecam with a border (Resolve tutorial, in ffmpeg)

```
[0:v][1:v]overlay=W-w-40:40           # cam over gameplay, 40 px inset
# border: draw a box behind the cam first
[0:v]drawbox=x=...:y=...:w=cam_w+8:h=cam_h+8:color=orange@1:t=fill[bg];
[bg][1:v]overlay=...
```

Or render a solid-colour track in your NLE and crop it slightly larger than the cam (the course's way).
Square/rounded cam: `crop` to the square region, `geq`/mask, or the Fusion circle-mask route in Resolve.

## Blend-mode layered effect (music-video look)

Premiere-native recipe; the ffmpeg equivalent of "duplicate + Lighten + circular mask + scale":

```
[0:v]split=3[base][d1][d2];
[d1]scale=iw*1.12:ih*1.12,gblur=sigma=2,eq=brightness=0.04[up1];
[base][up1]blend=all_mode=lighten:all_opacity=0.55[l1];
[l1][d2]blend=all_mode=lighten:all_opacity=0.35,format=yuv420p[v]
```

Masked/inverted circle: `geq` or `vignette`-style alpha; the exact Premiere mask is editorial, not
something to reproduce pixel-for-pixel.

## Speed ramp + flash

- Ramp: render the clip in two/three segments at different `setpts` factors and butt-join them; smooth
  by easing with `setpts` piecewise is not native — do the ramp in an NLE or blend 3 short segments at
  0.5×/1.5×/2.5× with 2-frame crossfades.
- Flash: `fade=t=in:st={peak-0.04}:d=0.04:color=white,fade=t=out:st={peak}:d=0.04:color=white` —
  or overlay a white `color` source with `fade` alpha for exact 0→100→0 control.

## Captions via ASS (better than drawtext for styling)

`ass=filename.ass` with `cwd` set to the file's folder (the `caption` subcommand does this).
Style line used: Impact, size = 5.5 % of height, outline = size/9, shadow = size/18, Alignment 2
(bottom centre), margin V = 12 % of height. Per-cue colour tags `{\c&H00FFFF&}` (yellow) etc.
The .ass is written next to the output, so the user can re-edit or reuse it.

## Proving captions rendered (no eyes needed)

Count pixels of the caption colour in a decoded frame (`-f rawvideo -pix_fmt rgb24`) within ±90 per
channel: gold `0xFFD61E` for stamps, `(245,245,245)` for white text. A few thousand pixels = the
stamp is there; single digits = it is not. Sample **mid-shot** (`start + dur/2`), never exactly on a cut:
a `fade=t=in:...:color=white` makes the boundary frame nearly all white and every measurement lies.

## Loudness (measured, not guessed)

```
ffmpeg -i mix.wav -filter_complex ebur128 -f null -      # parse "I: -18.2 LUFS"
ffmpeg -i mix.wav -af volume={target-measured}dB,alimiter=limit=0.891 ...
```

Two-pass measured gain landed at −14.9 LUFS for a −14 target (within 1 dB); one-pass `loudnorm`
under-shot to −18.2. `alimiter` with its default `level` re-normalizes and pushes true peak back to
≈0 dBFS — always pass `level=false` and a limit ≈0.80 (−1.9 dBFS) to land ≥−1.5 dBTP after AAC.

## Audio bed + SFX + ducking (ffmpeg route)

```
[music]atrim=0:dur,asetpts=N/SR/TB,volume=-12dB,aformat=channel_layouts=stereo[m];
[m][voice]sidechaincompress=threshold=0.03:ratio=8:attack=15:release=350[mduck];
[sfx]adelay=1450|1450,volume=-3dB[s0];
[voice][mduck][s0]amix=inputs=3:normalize=0:dropout_transition=0[a]
```

Probe first: if the video has no audio stream, drop `[voice]` and the sidechain (the kit does).

## Grade (single pass at the end)

```
eq=contrast=1.10:saturation=1.18:gamma=0.99,
unsharp=5:5:0.6:5:5:0.0,
vignette=angle=PI/5,
format=yuv420p
```

Bloom (the expensive-looking one): split → `gblur=sigma=14` → `blend=all_mode=screen:all_opacity=0.26`
(reference: `lol-clip-montage`). Keep opacity ≤0.35 or the blacks go grey. Do the blend in `gbrp` — on
yuv420p, screening the chroma planes (U/V ≈128) turns the frame magenta.
Vignette `angle`: larger = stronger; `PI/5` is ffmpeg's default, `PI/4.6` cost ~39 % of frame
luminance on a dark UI, `PI/6.5` is the subtle setting for menu/UI footage.
