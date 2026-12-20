# saintdoran TikTok style (measured, @saintdoran, 58 videos, 2026-12-19)

A popular LoL TikTok edit style, measured from the whole account rather than eyeballed.
Use it when the user asks for a TikTok-style LoL short (single play, big readable captions,
loud mix). The numbers below came from `yt-dlp` downloads analysed with ffmpeg scdet /
ebur128 and per-frame OpenCV profiles (scratch: `%LOCALAPPDATA%/hermes/cache/scratch/tt_saintdoran`,
files `style_metrics.json`, `style_profile.jsonl`, `facecam.jsonl`, `captions_ocr.jsonl`).

## Format

- **Vertical 9:16, 1080x1920** is the norm (40/58); the rest are 720x1280 (11), 576x1024 (6),
one landscape exception. Deliver 1080x1920.
- **60 fps** for most (38/58), 30 fps for the rest; keep the source's family, never duplicate
  frames to fake 60 from 30.
- **Duration: median 22.5 s**, p25 15.9 s, p75 33 s, range 12.7-64.8 s. One play per clip,
not a montage of many.

## Cuts

- **One continuous shot is the default**: 40/58 clips have ZERO scene cuts. Only 18 of 58
  have any cut at all, 26 cuts total across the whole account. The style is a single
play with framing/zoom work, not a fast-cut montage.
- Do not import the 1-cut-per-second montage rule into this style.

## Layout

- Gameplay fills most of the canvas: **panel width ~0.91, height ~0.72** of the frame.
- Background outside the panel is mixed: black bars 23/58, blurred or busy source 18/58,
solid colour 17/58. No single template is forced.
- Framing moves within the clip: median top-edge travel 51 px (at 480 px height),
64% of clips move more than 20 px - punch-ins / pans on the action are part of the style.

## Captions

- **Median 3 caption bands per video** (mean 3.2), only 5% with none. They are big on-screen
text lines, not a continuous subtitle track.
- Mostly white (median saturation 27) with yellow accents (hue peak ~20-40 in OpenCV 0-180 =
yellow/orange). Median band height 39 px at native scale (p90 136 px for meme-style text).
- Position spread: mid-screen 95 bands, top 49, bottom 39 - text sits over the action where it
matters, not only at the bottom.
- Short meme/phrase captions tied to what happens ("ADC IS COOKED", "STUNNED", "BANG."),
player names from the HUD ("POTENT213", "lol_nemesis"), and game-event lines.

## Audio

- **Loud**: median -10.3 LUFS integrated (range -17.3 to -7.2), peak over 0 dBFS on some
clips (clipped uploads). Treat ~-10 LUFS as the style target for TikTok, not -14.
- Music + game audio + voice mixed; beat strength varies, no single BPM across the account
(median autocorrelation peaks scattered 30-200 BPM) - track is picked per video.
- No beat-snapped cut grid exists because there are almost no cuts.

## What to make with this

For a user request in this style: pick ONE play from the source, vertical 1080x1920@source fps,
12-35 s, big white/yellow on-screen captions over the action (3-ish lines), punch-in on the
decisive moment, loud music bed under game audio, no rapid montage cutting. Keep every claim
backed by the HUD/OCR evidence rules of the parent skill.

## Build it: scripts/tiktok_style.py (verified)

```bash
python scripts/tiktok_style.py --src match.mp4 --in 5743.6 --out 5775.0 --punch-at 5744.6 \
  --caption '5745.0:5747.5:اولین کیل' --caption '5754.2:5756.2:لجندری' \
  --bg blur -o short.mp4
```

- `--in/--out/--punch-at` are SOURCE seconds; `--caption src_start:src_end:text` converts to
  output time. Captions render via drawtext with `text_shaping=1` (Persian in logical order).
- Panel 982x1382 at (49,269) = the measured 0.91/0.72 layout; `--bg blur|black` picks the fill;
  punch-in zooms 1.10x for 1.6 s at `--punch-at`.
- Verified 2026-12-19 on the STG vs Inks VOD: 31.4 s 1080x1920@60 out, decode clean,
  integrated -11.4 LUFS at `--lufs -10` (single-pass loudnorm lands ~1.4 LU low because of the
  -1 dBTP ceiling; run a second pass with measured values if you need exactly -10).
- Pitfalls found while building it (all fixed in the script, keep them in mind if you rewrite it):
  `-af` is silently ignored when `-filter_complex` is also used, so the audio MUST go through
  the same graph (`[0:a]atrim=...,loudnorm,aresample[aout]`); a `:` in the drawtext font path
  breaks the graph, so stage the font next to the output and use the bare filename with
  `cwd=output dir`; `[`/`]` inside drawtext text must be escaped.
