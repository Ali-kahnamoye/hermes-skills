---
name: lol-clip-montage
description: Use when editing raw LoL recordings into clips.
---

# LoL raw-recording → highlight clip

For a social Short built around ONE play in the TikTok style (single continuous shot,
big on-image captions, loud mix) use `references/tiktok-saintdoran-style.md` - it holds the
measured numbers (58 videos: 22.5 s median, zero cuts in 40/58, ~-10 LUFS) instead of guesses.

**Read the game before cutting it.** The `lol-knowledge` skill holds the champion kits, items, runes,
objective timers, kill-banner ladder and the EN→FA glossary — load it when a clip has to be understood
(what the play was, why it matters, which banner is real) before this skill turns it into cuts.

Input is usually a folder of short ShadowPlay/OBS captures (12–90 s each, `League of Legends (TM) Client YYYY-MM-DD HH-MM-SS.mp4`). Goal: pick the real fights, cut them, add music/effects/text, output one polished clip per requested style.

If the footage does not exist yet, or the user wants OBS set up properly first (encoder/bitrate choice, game source, dual-GPU black screen), do that with the `obs-recording-setup` skill and come back here with real files.

## 0. The excitement bar (learned the hard way)
A technically clean montage reads as "boring" to this user. Before rendering, check the cut against these numbers — they were the difference between rejected and accepted work:
- **Cut rate ≥ 1 cut/second** in the action blocks (40 cuts / 38 s worked; 28 cuts / 44 s did not). Mix 2-beat shots with a 1-beat rapid block at 1.4–1.5× speed, then breathe with two 4-beat slow-mo shots at 0.55–0.6× right before the climax.
- **Aggressive music, not generic EDM**: 140 BPM phonk/trap (808 glide, cowbell hook, hat rolls). 128 BPM saw-arp EDM is too polite.
- **Sound design on every hit**, not just music: whoosh 0.16 s before each cut, impact+crash on triple/pentakill, riser into the break, sub-boom on the title.
- **Picture punch**: bloom (split → `gblur=sigma=14` → `blend=all_mode=screen` at 0.26), teal-orange curves, `rgbashift` 2 px, vignette, light grain, white 0.04 s flash on cut shots.
- **Real stamps only** — the OCR kill banner (`DOUBLE KILL`, `PENTAKILL`) is the payoff frame; never invent a kill or KDA.
- Always deliver a **vertical 9:16 cut too** when the reference is a Short: landscape footage goes in a 1080×608 panel over its own blurred, darkened cover. See `references/v2-shock-edit.md`.

## 1. Inventory + triage, do not watch
- `ffprobe` every file: duration, resolution, fps, audio. Files < 1 s are broken captures — skip.
- Detect non-gameplay (TFT, client menu, post-game scoreboard) with the Windows OCR trick below; they waste montage slots. In TFT the HUD reads `Reroll / Lvl. 10 / Buy XP`; client menu reads `OVERVIEW / MATCH HISTORY / FIND MATCH`.

## 2. Find kills deterministically (OCR, not guessing)
Frame dump at 2 fps, then batch-OCR with the built-in Windows engine (no tesseract needed):
```bash
ffmpeg -i in.mp4 -vf "fps=2,scale=1600:-2" -q:v 4 "$DIR/vXX_%04d.jpg"
powershell.exe -NoProfile -ExecutionPolicy Bypass -File ocrdir.ps1 -Dir <frames> -Out out.tsv
```
PowerShell OCR core: `[Windows.Media.Ocr.OcrEngine]::TryCreateFromLanguage([Windows.Globalization.Language]::new("en-US"))`, feed `SoftwareBitmap` from `BitmapDecoder`, await via the `AsTask` reflection helper. ~0.15 s/frame in one process; launching PowerShell per frame is 10× slower.
Grep the TSV for `PENTAKILL|TRIPLE KILL|DOUBLE KILL|ACE|has slain|is on a killing spree`; timestamps = frame_index/2. A banner lingers ~2–3 s, so the *first* hit in an episode is the kill.

## 3. Cut plan
- Beat grid: `beat = 60/BPM`. Express every shot length in beats (4 beats establishing, 2 beats for fast blocks) and render each shot to exactly `beats*beat` seconds — cuts then land on the music automatically. When the slice you want is not a beat multiple, **derive the speed from the beat** instead of rounding time: `out_beats = max(2, round(src_dur/target_speed/beat))`, `speed = src_dur/(out_beats*beat)`, then `-t out_beats*beat` and assert the probe. Build the music/SFX cue list from the same boundary array so nothing slides.
- In-point ≈ first kill OCR hit − 1.2 s; keep 0.3 s of pre-roll so the swing is visible.
- Verify every in-point before rendering: extract the frame, OCR it (should show a kill/slain line) and check mean luminance (a 0–10 mean = black frame). Motion energy alone is a poor signal — LoL fights are often static-camera.
- Slow-mo slot goes *on* the multi-kill, not before it (start it at the kill timestamp).

## 4. Per-shot ffmpeg chain that looks professional
```
scale=2112:1320:force_original_aspect_ratio=increase,
crop=trunc(iw/1.10/2)*2:trunc(ih/1.10/2)*2:x='(iw-ow)/2+5*sin(t*37)':y='(ih-oh)/2+5*cos(t*41)',
scale=1920:1080,setpts=PTS/1.15,fps=60,
eq=contrast=1.09:saturation=1.30:gamma=1.02,unsharp=5:5:0.6:5:5:0.0,vignette=angle=PI/4.5,
fade=t=in:st=0:d=0.07:color=white,format=yuv420p
```
- Punch-in = crop to `iw/z` then scale back up (crop x/y accept `t`, crop *w/h do not* — so never try to animate zoom with crop size).
- `zoompan` jitters on gameplay; prefer static punch + shake.
- White `fade` of 0.07 s at every cut reads as a hit flash and hides imperfect cut points.
- Concat demuxer needs identical codec params; render every shot with the same `-c:v libx264 -pix_fmt yuv420p -r 60 -t <exact>`. Prefer the `concat` **filter** (one `-i` per shot) with **both** output labels `[cv][ca]` — `concat=n=N:v=1:a=1` with only `[v]` labelled fails with "Output with label 'a' does not exist". Full verified builder + chains: the ffmpeg-recipes reference inside the `gaming-video-editing` skill.

## 5. Audio
No stock music needed — synthesize (`numpy` + `wave`): kick/clap/hats, saw bass with sidechain duck, 16th arp, riser + impact, FFT-convolution reverb, tanh limiter. Beds: **140 BPM A-minor phonk** for the shock montage (808 glide + cowbell + hat rolls), 128 BPM Am-F-C-G as the softer fallback, 100 BPM goofy oom-pah for meme clips. Mix `music*1.0 + game*0.30 + sfx*0.95`, finish with `-af loudnorm=I=-13:TP=-1.0:LRA=9`.
SFX from the same synth, placed on the timeline (not baked per shot): whoosh before cuts, impact/crash on stamps, riser into the break, record scratch + trombone wah-wah on a freeze gag, boing on the comeback, ding on the end card.

## 5b. Fun clips: the reference format this user likes
Funny LoL Shorts in this niche (`@Rankgot_lol` style) are **not** montages: vertical 1080×1920, the gameplay stays in frame, and huge yellow/white meme captions sit **on the gameplay** (impact-style, heavy black stroke), plus a small channel watermark. Numbered entries work only if you actually have that many genuinely funny moments — one real gag presented well beats a padded "Top 5".

**Highlight/MVP shorts in the `@WayOfTheTempest` mood** (champion-portrait intro card → gameplay →
ACE payoff) are measured and rebuilt in `references/tempest-shorts-format.md` — card timings, splash
crop coordinates, caption position, 160 BPM phonk bed and the exact `G:/lol-shorts-tempest` build.

## 6. Text overlays
`drawtext` with `C:/Windows/Fonts/impact.ttf` (copy next to cwd, reference as `impact.ttf`, avoids `C\:` escaping), `borderw=8-12`, `shadowy=size//26`, alpha envelope for fade in/out:
```
alpha='if(lt(t,T0),0,if(lt(t,T0+.15),(t-T0)/.15,if(lt(t,T1-.15),1,if(lt(t,T1),(T1-t)/.15,0))))'
enable='between(t,T0,T1)'
```
Persian captions work with `tahoma.ttf`/`tahomabd.ttf` (ffmpeg build has libfribidi, `text_shaping` on by default) — pass the string in logical order, no manual reversing.

## Pitfalls
- **Long tournament/stream VODs have their own recipe** — see `references/tournament-vod.md`
  (map pre-show vs game first, detect kills from the bottom KDA strip, one continuous fight per clip,
  team card opener, music built from the death list).
- **Classify before cutting.** Raw captures fall into distinct reference classes with different aspect,
  caption style, cut rate and music; see `references/class-taxonomy.md`. Cutting everything as one
  aggressive montage is the fastest way to miss what the user actually asked for.
- **A plan file can silently drift from the rendered shots.** If something rewrites `cutplan.json` /
  `shots.tsv` after the shots were rendered, every later cut lands on the wrong frame while lengths still
  match. Compare mtimes (`ls -la cutplan.json shots.tsv shots/`) and re-render all shots whenever the plan
  is regenerated.
- **Blender VSE text watermark: font_size 26 is invisible at 1080p.** Use `size >= 40`, `outline: true`
  and `color [1,1,1,0.8]`, then verify numerically (count pixels > 190 in the bottom-right 500×110 crop).
  An `@handle` that photographs as "no watermark" is worse than none.
- **`noise` grain kills bitrate.** `noise=alls=6:allf=t` with `-crf 17` produced a 149 MB / 38 s file (31 Mbps) because film grain is incompressible. Keep grain at `alls=3` and encode at `-crf 20` — same look, ~61 MB.
- **Concatenated segments can carry non-zero start PTS**, and every `drawtext` `alpha`/`enable` window then evaluates against the wrong `t`: card titles silently never appear while body captions render fine. Fix by prepending `setpts=N/(60*TB),fps=60,` to the final `-vf` chain.
- **Cards must be rendered at the output canvas size.** A 1920x1080 outro card inside a 1080x1920 sequence makes concat drop it silently — the file comes out shorter than the timeline and the end card vanishes. Use the same `WxH` for cards as for the body.
- **Nano Banana / Gemini image models cannot output video.** They take images and return images; "give it the video and let it make a clip" is not a thing. Use them for the thumbnail, title card or stylized key frames, then composite those into the ffmpeg edit and say plainly what the tool can and cannot do.
- **`:` inside drawtext text breaks the filtergraph** (`Unable to parse ... Error opening output file: Invalid argument`). Escape as `\:` or drop the colon. A graph that works with one caption can fail the moment you add `پینگ: ۹۹۹۹`.
- **`h264_nvenc` in the bundled ffmpeg takes `-rc vbr -cq N`**; `-rc cq` fails with
  "Unable to parse rc option value \"cq\"".
- **`drawtext` alpha evaluates to 0 at t=0** — a one-frame cover/PNG with an alpha fade renders
  no text; use plain drawtext on stills.
- Write `y=(h-text_h)/2+(-330)`, not `+-330`.
- MSYS bash: `/g/...` and `$TMPDIR` paths are NOT translated for native ffmpeg/ffprobe — `cd` into the folder and use relative names, or pass `G:/lol video/...` forward-slash paths.
- A shot whose `ss + beats*beat*speed` exceeds the source duration silently shortens → the whole beat grid drifts. Clamp the in-point, then assert the rendered duration equals `beats*beat`.
- Cloud `vision_analyze` times out on 1200px+ frames; a local `qwen3.5:9b` via Ollama `POST /api/generate` (image as base64 `images[]`) is a reliable fallback for "is this a fight or walking?" checks. Use it in 2×2/2×3 collages (~15–20 s per call).

## Deliverable
`1920x1080 @ 60 fps, h264 crf 19-21, aac 192k, +faststart`; keep the player's IGN as the title card, but never invent a KDA or champion name — read it from the OCR text.

On-screen text stays **English** for this user (they asked explicitly; do not ship Persian captions unless requested). Reference style they like: @Rankgot_lol "Ranking Funniest LoL Moments" — vertical 9:16, huge yellow/white Impact captions sitting on the gameplay, numbered moments, small IGN watermark, blurred-fill background when the source is 16:9. Filenames carry the edition (`*_EDITION_v2.mp4`, `*_SHORTS_v2.mp4`) and the previous cut is left in place so the user can compare.
