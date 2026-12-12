# The v2 "shock" edit: exact recipes

Measured-good numbers and filtergraphs for the aggressive montage. Everything here was rendered end-to-end at 1920×1080@60 and 1080×1920@60 from 2304×1440 source.

## Timeline shape (140 BPM, beat = 0.4286 s, 88 beats = 37.71 s)
| block | beats | content |
|---|---|---|
| intro | 4 | black → 1-beat flash frame of the climax → black → title shot |
| body A | 32 | 8 shots × 4 beats |
| break | 8 | 2 shots × 4 beats at 0.55–0.6× (slow-mo ON the multi-kill) |
| body B | 32 | 24 shots × 2 beats, speeds 1.0/1.15/1.3 cycling |
| rapid | 8 | 8 shots × 1 beat at 1.45× |
| climax | 12 | pentakill at 0.55× |
| outro | 4 | black + GG |
Delivering 40 cuts in 37.7 s is the difference between "edited" and "reposted footage".

## In-point formula
A kill banner appears ~0.15 s AFTER the kill, so:
`ss = kill_t + tail - (beats*beat*speed)`, `tail = 0.15` (0.55 for the climax so the banner sits mid-shot).
Clamp `ss` to `[0, dur - srclen - 0.05]` and assert the rendered duration equals `beats*beat` — a clamped shot silently desyncs every later cut.

## Per-shot filter_complex (16:9)
```
[0:v]scale=2304:1440:force_original_aspect_ratio=increase,crop=2304:1440,
crop=trunc(iw/Z/2)*2:trunc(ih/Z/2)*2:x='(iw-ow)/2+9*exp(-7*t)*sin(71*t)':y='(ih-oh)/2+9*exp(-7*t)*cos(63*t)',
scale=1920:1080,setpts=PTS/SPEED,fps=60,
eq=contrast=1.15:saturation=1.34:gamma=0.98:brightness=0.012,
curves=all='0/0 0.25/0.19 0.6/0.66 1/1',unsharp=5:5:0.8:5:5:0.0,
split=2[base][gl];[gl]gblur=sigma=14,eq=brightness=0.05[g2];
[base][g2]blend=all_mode=screen:all_opacity=0.26,
rgbashift=rh=2:bh=-2:gv=1,vignette=angle=PI/5,noise=alls=3:allf=t,
fade=t=in:st=0:d=0.04:color=white,format=yuv420p[v]
```
- `Z` (punch): 1.12 body, 1.08 triple, 1.02 climax. Bigger Z on the climax hides the arena and looks wrong.
- Shake amplitude decays (`exp(-7*t)`) — a constant-amplitude shake reads as a broken stabiliser.
- Bloom is the single cheapest "expensive-looking" filter; blend at 0.26, never above 0.35 (it greys the blacks).

## Vertical Shorts composite (landscape → 9:16)
```
[0:v]split=3[fg0][bg0][gl0];
[fg0]scale=1080:608[fg];
[bg0]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,gblur=sigma=32,
     eq=brightness=-0.24:saturation=1.1:contrast=1.08[bg];
[gl0]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,gblur=sigma=24,eq=brightness=0.05[glow];
[bg][glow]blend=all_mode=screen:all_opacity=0.16[l1];
[l1][fg]overlay=0:656,<drawtext…>,format=yuv420p[v]
```
Text zones on the 1080×1920 canvas: title `y=170`, sub `y=470`, stamps `y=1380`, footer `y=1790`, credit `y=1860`; keep gameplay 656–1264 clear. A retention bar (`drawbox w='1080*t/TOTAL':h=7` full-width at y=0) is cheap and reads as "official Short".

## Caption inventory that works
| slot | text | font | size | colour |
|---|---|---|---|---|
| title | `1V9` + IGN + mode | impact / tahomabd | 240–300 / 44 | white on black stroke, red+cyan ghosts at ±7 px for the glitch frame |
| stamp | `PENTAKILL` | impact | 150–175 | `0xFFD54A` |
| end | `GG` | impact | 200–230 | white |
| corner | `@HANDLE` | impact | 26, alpha 0.45 | white |
Ghost layers need `borderw=0` and `mul=0.7`, or the stroke swallows the offset.

## Audio bus
`music*1.0 + game*0.30 + sfx*0.95`, then `-af loudnorm=I=-13:TP=-1.0:LRA=9`. Game audio above ~0.35 fights the kick; below 0.25 the clip feels disconnected from the match.
SFX placement: whoosh at `cut-0.16 s` (skip every other cut), impact + crash at the first frame of each stamp shot, riser 0.85 s before the rapid block, sub-boom at t=0.

## QA before delivery
- `ffmpeg -v error -i out.mp4 -f null -` → decode-clean.
- OCR contact strip of the finished file: count frames containing `slain|KILL|ACE` — aim for ≥30 % of samples, and check the gaps (two 3 s stretches with no kill text means a walking shot slipped in).
- Big impact-font captions are often invisible to Windows OCR — confirm those with a vision model, not OCR.
