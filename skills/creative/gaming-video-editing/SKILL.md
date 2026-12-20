---
name: gaming-video-editing
description: "Use when editing gameplay into YouTube videos or Shorts."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [video, editing, gaming, youtube, shorts, retention, sfx, memes, captions, ffmpeg]
    category: creative
    related_skills: [lol-clip-montage, lol-knowledge, obs-recording-setup, video-editing, reels-video-editing, pro-video-director, blender-video-editing]
    requires_toolsets: [terminal]
---

# Gaming video editing

For the TikTok single-play style (vertical 1080x1920, one continuous shot, big on-image
captions, ~-10 LUFS loud mix) the measured spec lives in the `lol-clip-montage` skill as its
`references/tiktok-saintdoran-style.md` file (58 videos of @saintdoran, numbers not guesses) -
load that skill to read it. — raw gameplay → publishable cut

Built from nine editing tutorials the user supplied (2026-12), distilled into rules + verified ffmpeg
recipes. Sources and timestamps: `references/tutorials.md`. The 4-hour course: `references/course/`.
Measured pacing of those videos: `references/pacing-analysis.md`.

## When to use

- The user hands over gameplay recordings and wants a YouTube video, a funny-moments edit, a montage,
  or a Short cut from it ("ادیت کن", "یه ویدیو خوب بساز", "مثل فلانی").
- The edit needs retention structure, sound design, memes, captions, or a cinematic opener.
- Pair with: `obs-recording-setup` (capture first), `lol-knowledge` (understand the play before cutting),
  `lol-clip-montage` (LoL highlight/Tempest formats, verified shock-edit numbers),
  `reels-video-editing` (9:16 compositing and transitions), `video-editing` (general toolkit),
  `blender-video-editing` (VSE titles/3D), `hyperframes`/`remotion` (animated graphics).

## The model — what separates the top 1 %

1. **Retention is structure, not effects.** Hook in the first 30 s, re-hook every 20–40 s, deliver the
   promise the thumbnail made. Spend half the edit time on the first minute (2.5 h of a 5 h edit);
   the first 10–15 s get hours. A long intro that "spoils" the payoff kills the reason to stay.
   State the **outcome**, not the content (the "so that" rule: five chords *so that* you can play
   50 songs). A short human intro (name + smile within the first ~60 s) earns its place.
2. **Cutting is the hard part, not the effects.** Keep only three things: **gaming moments** (cool
   plays), **funny moments**, and **context/goal** (what you're trying to do, so the viewer is curious
   about the outcome). Everything else — walking, dead air, inventory screens, repeated lines — goes.
3. **Sound is half the edit.** Music sets mood per section; SFX punctuate every meaningful action.
   Silence is a tool too: drop the music for the punchline or the reveal.
4. **One focal point at a time.** If you chase an enemy, stay on that enemy until the encounter
   resolves; don't cut to a new target mid-action. No two competing texts on screen.
5. **Polish is a small set of moves used consistently** — punch-in, flash, short crossfade, grade —
   not a different effect on every cut. Over-editing is a mistake; editing supplements the video.

## Pipeline (do it in this order)

0. **Capture** — see `obs-recording-setup`: 60 fps, high bitrate, **mic and game audio on separate
   tracks**, facecam recorded separately if possible (more freedom in post). If it doesn't exist yet,
   fix capture before editing; post cannot rescue a 30 fps mushy source.
1. **Ingest & sync** — probe every file (`ffprobe`), then sync facecam + gameplay by waveform
   (Resolve *Auto Align Clips → Waveform*; CapCut *Sync video to sound*; Premiere *Synchronize*).
   Multiple angles → Multicam. Optional proxies for smooth scrubbing (half-res H.264/ProRes Proxy,
   proxy subfolder next to media — never on C:).
2. **Rough cut** — watch at **2× speed** (Resolve: press L twice). If it's boring at 2× it's boring at
   1×. Mark boring spots (M), then cut big first, medium second, small last — after pass 1 the video
   must already be watchable.
3. **Story pass** — trim the prelude (start on the first usable line), butt-join stumbles, add J/L cuts
   where a hard cut feels rude, keep dramatic pauses short but present.
4. **Sound pass** — SFX on actions, music per section, duck music under voice, level the mix.
5. **Visual pass** — punch-ins, overlays, memes, captions, grade, transitions. One transition grammar
   for the whole video (usually: hard cut + a single blend/slide for a different source).
6. **Export & QC** — see below; verify numbers, not vibes.

## Cutting rules that survived every tutorial

- **Rank every moment 1–10.** Cut the 6s, even if they were funny. The shorter the video, the harder
  you cut; one real gag presented well beats padding.
- **Butt-join, then insure with a very short crossfade** (~2–6 frames). A raw join is audible; a tiny
  crossfade "blends into itself". Do not use a big crossfade on every cut — it reads amateur.
- **Cut on the sound**, at the end of a spoken syllable, not on a clean frame gap.
- **Hide jump cuts under a screen change**: cut exactly where the new visual starts, and don't leave the
  mouth closed mid-sentence on the outgoing clip (check in the preview). Punch-in (zoom + reposition)
  masks a cut in talking-head footage — pick **one punch value** (e.g. 1.10) and reuse it; align the
  eyes to the same screen position before/after.
- **J/L cuts**: separate audio (Alt+drag in Premiere; detach in Resolve) and offset the edges — L =
  previous audio carries into the incoming video, J = incoming audio starts before its video.
- **Cut filler words and breaths** (the intake of breath before the first line), but keep deliberate
  dramatic pauses. Remove inter-take gaps: the waveform dips at the last word and rises on the next.
- **Front-load effort, not effects**: fast cut rate early is good, but dumping memes in the first 30 s
  is not a hook — the hook is the promise + the first real moment.

## Pacing targets (measured from the source tutorials)

| content type | cuts/min | median shot | notes |
|---|---|---|---|
| meme-heavy edit | **18–22** | **1.5–2.5 s** | meme inserts are the sub-1 s shots |
| "top 1 %" gaming video | **18** | **2.4 s** | fastest of the talking-head references |
| gaming tutorial | **12–15** | **2.6–2.7 s** | even talking heads edit at this rate |
| CapCut edit walkthrough | **8** | **3.8 s** | slower, demo-heavy |
| cinematic footage | **2–3** | **8–12 s** | long holds; dolly moves |
| montage action block | **40+/min** | — | from `lol-clip-montage`: ≥1 cut/s in bursts |

Use the cuts/min as a *floor for retention*, not a quota: bursts of 1 s shots then a 4-beat breath.
Match audio and visual energy: never use upbeat music to patch a slow section — re-record or cut it.

## Sound design

**Levels (first principles from the DaVinci tutorial + course)**
- Dialogue bus peaks ≈ **−10 dB**; game audio **−10 dB under voice** (rough mix), then a **ducker**
  sidechained to the dialogue track (slow hold/rise so it doesn't pump; duck only as deep as needed).
- Carve space: dip the game/music track **1–2 kHz** by a few dB where the voice sits, then raise the
  track gain. Dialogue chain: compressor preset (dialog), makeup gain so it reads −5…−10 dB on the meter.
- Final: **loudnorm to −14 LUFS integrated, TP −1 dB**, two-pass or measured (the kit does this).
- Keep the master out of the red: peaks above −3 dB risk crackle; brief red only for a comedic scream.

**SFX library and placement grid**
| cue | when | length |
|---|---|---|
| whoosh | 0.12–0.20 s **before** a cut / overlay slide-in / speed ramp | 0.3–0.5 s |
| impact / punch | on the cut, hit or landing | 0.4–0.8 s |
| riser | 0.8–1.6 s into a section change or the rapid block | 1–2 s |
| sub-boom | title, reveal, first frame of the climax | 0.8–1.2 s |
| pop/click | text or meme popping in, photo appearing | 0.05–0.2 s |
| ragdoll / Wilhelm / cartoon | funny falls and deaths | 0.5–1.5 s |

- **Vary them**: rotate at least **3 variations** of a whoosh; the same SFX every cut feels wrong.
- Exaggerate: duplicate the original reaction audio, loudness-match and crossfade to double it; boost
    the punchline word with a short volume keyframe.
- Use source audio as SFX: extracted applause, crowd, or a single in-game sound, on its own mono track,
  keyframed loud→fading.

**Music**
- Pick per **mood/section** (funny, tension, epic, goofy), not one loop for 10 minutes; you may
  **switch tracks on transitions**, and you may **pause the music** for a beat.
- **Cut to the beat**: scrub with audio preview on, put cuts on beats you choose intentionally.
  In CapCut use beat markers; montage action must land on downbeats.
- Beat math: `beat = 60/BPM`. 160 BPM phonk → 0.375 s per beat; 140 → 0.4286 s (see `lol-clip-montage`).
- Copyright: never random songs. YouTube Audio Library (free, monetizable), Epidemic Sound / Artlist /
  Lickd (paid). "It's a meme" is not a license.

## Visual polish (the recurring moves)

- **Punch-in / keyframed zoom**: start keyframe on Scale + Position (stopwatch), move ~5 frames (or
  1 frame for an instant punch), scale up and reposition to centre the subject. Add **hold keyframes**
  (identical values) so the framing doesn't drift back. One consistent punch value per video.
  Disguise a cut by punching in *on* the cut; align eye-line.
- **Speed ramp**: 1.8× on the action; in Premiere use the Pen tool (P) to add speed keyframes, drag
  with V, and smooth the transition with **bezier handles**. A **spike** = second keyframe right next
  to the first, shaped sharp — the Fortnite-montage move.
- **Flash on the peak**: white color matte, **~5 frames**, opacity **0 → 100 → 0** with the middle
  keyframe exactly on the ramp peak (optionally on a beat). A static white `fade` of 0.04–0.07 s at
  every hard cut is the cheap version and hides imperfect cut points.
- **Blend-mode layer effect** (music-video look): duplicate clip above, blend mode **Lighten**, scale
  up; circular mask **inverted**, raise expansion + feather; duplicate and repeat; add a color preset.
- **Transitions**: hard cut is the default. Keep a single blend for source changes (Blur Dissolve,
  Additive Dissolve, slide for a different source). Make them **short**; never a different effect per cut.
- **Grade once, subtly**: slight brightness, contrast, saturation ~1.1–1.2, sharpen radius ~0.45–0.47
  (Resolve). Grayscale is a comedy tool (death gag). Avoid double-grading per clip.
- **Overlays/PiP**: facecam as a rounded/rectangle mask in a corner; add a **solid-color track behind
  it** as a border; circle crop via Fusion mask for a stylized cam; drop shadow for legibility.
  Full-screen the facecam on big reactions and **bookend** the video (start and end full-screen).
- **Adjustment layers** apply one effect (blur, shake) to everything below; **compound clips** let one
  keyframe/fade drive a group.
- **Zoom-to-detail**: keyframe Scale + Position to push into the HUD/kill feed when you talk about it.

## Memes — the three formats that work

1. **Quick meme** (reaction insert): relevant image/clip on a track above, I/O trim, **−6 dB** audio if
   the meter hits red, scale/position so it makes sense, horizontal-flip if the subject should face the
   action, crop junk, **frame hold**, then a small **punch-in via adjustment layer + Transform**
   keyframed 1 frame before it pops. Use **once per video**.
2. **DIY meme** (movie clip + labels): trim the scene, unlink audio (Ctrl+L) and keep the iconic sound,
   hide the watermark by scaling, label the characters with the players' names. Text: Montserrat,
   centered, **black fill, black stroke width ~14, black drop shadow**. Keyframe the text position
   every ~3 frames to track a moving character; cut text at the same points as the film cuts.
3. **Flash meme** (reaction image + text on a flash): nest image + text, Transform keyframe scale
   pop-in (squeezed velocity in, stretched out), then adjustment-layer Transform zooms a little more;
   keyframe position up/down every 3–4 frames for ~8 frames (screen shake), reset at the end;
   **white matte ~8 frames**, opacity 0→100→0, blend **Overlay**; **Gaussian blur ~5** on the gameplay
   behind the meme for depth.

Rules: relevance to the moment > template quality; place after a punchy line; don't meme every 10 s;
never put a meme where the game's own text/UI carries the information.

## Captions / subtitles

- **1–3 words per caption card**; bold easy-read font; **stroke/outline** essential; optional drop shadow.
- White for a solo speaker; **yellow / blue / red** to color-code speakers in a group.
- Animate with a bounce/pop (CapCut default text effect with duration dial; upgrade caption to graphic
  in Premiere then apply a preset). At minimum caption **the intro** — it retains viewers.
- Legibility fixes, in order: heavy stroke (white text + black stroke), drop shadow, background box.
  If it's hard to read at normal speed it fails. Never cover the title or the kill feed.
- Safe zones on 1080×1920: keep the middle 608 px of gameplay clear; captions near `y=1380`, title
  `y=170`, footer `y=1790` (see `reels-video-editing`).
- On LoL footage the bottom HUD is busy (abilities, KDA, respawn banner) — put captions just above the
  ability bar or top-third, not on the death banner. In practice pass `--bottom-ratio 0.18–0.22`
  (default 0.12 sits on the respawn banner; verified in the demo).

## Cinematics (LoL)

Tool: **Lolnam** cinematic editor (Discord). Needs a played game → match history → download replay
(demos expire ~2 weeks). Set keybinds (camera position/rotation, tilt, roll, FOV). Set game FPS to 30
so the camera rig moves slower/smoother while recording. Hide all HUD. Skybox: install League Director,
link its `ProgramData/League Director/resources/skybox` folder, pick e.g. `night.dds`. DOF on with
**particles off** for a clean pass; fog/fog height; near clip ~10. Camera path: **A** = position/FOV
keyframe, **K** = rotation keyframe; shift-drag a box and right-click **Auto Ease** for smooth moves.
Slow-mo: sequence speed **1 → 0.3 → 0.1** at the slowest point, record with OBS. POV: zoom in, particles
on, skip to the kill, low DOF, hide UI. **Detach the camera before deleting keyframes.**

## Export

- YouTube long-form: H.264/H.265, **timeline resolution/fps** (1080p60 or 1440p), quality "Best/Automatic".
  Upscale the timeline to **3840×2160** even from 1080p — YouTube then gives it the better codec at
  recompression (the DaVinci guide's trick). Audio AAC 320 kbps (or 192 kbps), 48 kHz, −14 LUFS.
- Shorts: **1080×1920, 30 or 60 fps**, 8–12 Mbps H.264, `+faststart`.
- CapCut: built-in copyright check before export.
- Deliver the **safe master** (no licensed music) + a `_mute` copy when a platform trend sound will be
  attached in-app.

## QC — numbers first, eyes second

- `ffprobe` duration/fps/resolution/pix_fmt; `ffmpeg -v error -i out.mp4 -f null -` must exit clean.
- Measured loudness (`ebur128` or the kit's 2-pass mix) ≈ **−14 LUFS**, true peak ≤ −1 dB.
- Watch at **2×** first: anything boring there is boring at 1×; then watch **on a phone with sound**.
- First 30 s: does it deliver the thumbnail promise? Is the payoff unspoiled? Any dead air?
- Check every cut with a closed mouth / mid-sentence mismatch; check caption safe zones; check the meme
  isn't covering the only readable game text.
- In-game truth: never invent a kill, rank, KDA or scoreboard state (see `lol-knowledge`).

## Automate it here

`scripts/gaming_kit.py` (verified on this host) and `scripts/sfx.py`:

```bash
PY="$HOME/AppData/Local/Python/pythoncore-3.14-64/python.exe"
KIT="$HOME/AppData/Local/hermes/skills/creative/gaming-video-editing/scripts/gaming_kit.py"

# beat grid for a 160 BPM track
$PY $KIT beatgrid --bpm 160 --dur 12

# render one beat-exact shot with punch + shake + flash
$PY $KIT shot --src game.mp4 --in 3.2 --dur 1.6 --bpm 160 --beats 4 \
    --speed 1.15 --punch 1.10 --shake 4 --flash 0.05 --size 1080x1920 -o shot01.mp4

# burn captions from a cues JSON (Impact, black stroke, colour per speaker)
$PY $KIT caption --in timeline.mp4 --cues cues.json -o captioned.mp4

# pop a meme PNG over the footage (pop-in + optional background blur)
$PY $KIT meme --in captioned.mp4 --png meme.png --start 3.0 --dur 1.2 --pos tr --scale 0.34 -o memed.mp4

# music + placed SFX + ducking + 2-pass loudness (-14 LUFS)
$PY $KIT mix --video memed.mp4 --music bed.wav --music-db -12 \
    --sfx "whoosh.wav@1.45,impact.wav@3.02" -o final.mp4

# synthesize a copyright-free SFX set once
$PY scripts/sfx.py sfx_out
```

A full verified build (6 shots, 24 beats, captions, meme, 8-track mix) is in
`templates/build_vertical_short.py`; the installed copy rendered 1080×1920@60, 8.98 s, −14.5 LUFS (verified).

## Hard rules & pitfalls (learned the hard way)

- **`blend=all_mode=screen` on yuv420p wrecks colour**: it screens the chroma planes too, and U/V sit at 128, so the output turns violently magenta (measured R150 G6 B175). `format=gbrp` before the bloom/confetti blend and `format=yuv420p` after; verify with per-channel means, not by eye.
- **Only render deliverables to absolute paths**: an ffmpeg output given as a bare filename plus `cwd=` a subfolder writes there, and the next stage keeps reading an older file from the expected folder — the video silently builds from stale shots (durations matched, 6x too dark). Print/assert the mtime of every intermediate you reuse.
- **`concat` demuxer drops frames from CFR shots** (10 verified 1.6/0.8 s shots concatenated to 11.2 s instead of 12.0). Use the `concat` *filter* with one `-i` per shot; it is frame-exact.
- **`overlay` inside a vertical layout changes SAR** → the next `concat` fails with "SAR 114624:114637 do not match". Append `setsar=1` after every overlay in a layout chain.
- **`fontfile='C\\:/Windows/Fonts/impact.ttf'` parses in `-vf` but fails in `-filter_complex`** ("No option name near '/Windows/Fonts...'"). Copy the ttf next to the job, `cwd` into that folder, pass `fontfile='impact.ttf'`.
- **A concatenated timeline is only as long as its shots**: sum the shot durations in code and assert the concat equals that number; a plan of 8+2 beats at 150 BPM is 11.2 s, not the 12.0 s you assumed.
- **Beat-lock every shot instead of trusting the speed you wanted**: `out_beats = max(2, round(src_dur/target_speed/BEAT))`, then `speed = src_dur/(out_beats*BEAT)` and render with `-t out_beats*BEAT`, asserting the probed duration. Pick the speed from the beat, not the beat from the speed — otherwise cuts drift by fractions of a beat and every placed SFX slides off the picture. Build the audio cues from the same boundary list.
- **`concat=...:v=1:a=1` needs BOTH output labels**: `[cv][ca]`, then grade/format the video on one chain and `aformat` the audio on the other. Labelling only `[v]` fails with "Output with label 'a' does not exist in any defined filter graph".
- **Mute the source on slow-mo shots and normalize the voice track before ducking**: `atempo`-stretched caster/game speech sounds drunk, so set `volume=0` there and let music + an impact carry the beat; a broadcast VOD's audio often sits at −35 dBFS RMS, so scale it to ≈−22 dBFS RMS *before* sidechaining the music under it, or the voice is inaudible in the mix.
- **QC frames must be sampled mid-shot**: with `fade=t=in:...:color=white` on every cut, a frame captured at a boundary is almost pure white and reads as "washed out/blank" (cost two rebuilds chasing a colour bug that did not exist). Sample `start + dur/2`, and prove burnt-in captions by counting caption-colour pixels instead of trusting vision.

- **`ass=path` breaks on backticks/colons** in the path. Write the .ass, `cwd` into its folder, and pass
  the bare filename to the filter.
- **`drawtext` with a `C:\...` font path** needs `fontfile=C\\:/...` in a filtergraph passed through
  bash — or copy the .ttf next to the job and use a relative name (safer).
- **A video with no audio stream** makes `[0:a]sidechaincompress` fail the whole graph; probe first and
  mix music+SFX only.
- **One-pass `loudnorm` under-shoots** (measured −18 for a −14 target). Do a measured pass, apply linear
  gain, then limit.
- **Concat demuxer needs identical codec params**; render every shot with the same size/fps/pix_fmt and
  assert the duration of each shot before concatenating.
- **A shot longer than its source silently shortens** and drifts every later beat. Clamp the in-point and
  assert `duration == beats × 60/BPM`.
- **`drawbox` w-expressions cannot read time**: `w='1080*t/TOTAL'` renders a full-width bar from
  frame 0 (in drawbox, `t` is thickness, not timestamp). For a progress bar, emit N stepped
  drawboxes gated with `enable='between(t,a,b)'` — 40 steps is smooth enough (verified in the v5 Short).
- **Film grain kills bitrate** (149 MB / 38 s at crf 17). Keep grain at 3 and crf ~20.
- **Never bake a licensed trend track** into the master; ship `_mute` copies instead.
- **Check frames numerically when vision times out**: a 480 px frame is enough to print mean Y and mean R/G/B per timestamp (`-f rawvideo -pix_fmt rgb24`), and the Windows OCR worker in `C:\AI-Video-Editor\scripts\win_ocr_worker.ps1` (one image path per stdin line, JSON out) proves whether the game UI is still legible after a grade. Big contact sheets and 1080p PNGs routinely fail `vision_analyze`.
- **A source with no gameplay cannot become a montage**: probe it first (`fps=4,signalstats` YAVG per 0.25 s + a frame grid). Client/menu screens sit at Y 25-50 while real SR gameplay is 90-110; a 12 s "gameplay" clip that is only the honour/victory screens should become a victory short, and the user must be told that no kill or fight exists in the file.

## References

| file | content |
|---|---|
| `references/tutorials.md` | all nine source videos distilled with timestamps |
| `references/course/part1.md` … `part4.md` | the 4-hour course: Resolve workflow, audio, full edit, mistakes |
| `references/pacing-analysis.md` | measured cuts/min + shot medians of every source |
| `references/ffmpeg-recipes.md` | exact filter chains behind the kit + extra recipes (vertical panel, PiP, blend layers, beat-locked montage builder, broadcast audio normalize/duck, caption pixel-proof) |
| `templates/build_vertical_short.py` | verified end-to-end demo build script |
