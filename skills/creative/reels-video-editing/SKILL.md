---
name: reels-video-editing
description: Use when building Reels/Shorts from stills and clips.
version: 1.0.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [video, ffmpeg, instagram, reels, beat-sync, vertical-video]
    related_skills: [ascii-video, manim-video, songwriting-and-ai-music]
---

# Short-form vertical video (Reels / Shorts) from a media folder

## When to Use

Use when the user points at a folder of photos and/or clips and wants an Instagram/TikTok-ready vertical video — words like "clip", "reel", "edit", "برای پیج", "اهنگ ترند", or a request for transitions/beat-synced cuts. Also use when they ask to turn product stills into social video, or to "improve the quality" of footage before posting.

## Output contract (applies to every instance)

- **1080x1920, 30 fps CFR, H.264 High, CRF 18-20, AAC 192k/48k, `+faststart`.** 15-35 s per reel.
- **Never modify the source folder.** Render into a scratch dir, copy finals out. Hash the sources before and after and state "sources unchanged" in the report.
- **Never change what the subject *is*.** Garment type, size, colour, construction, product details stay byte-for-byte truthful. "Improve quality" means resample + mild unsharp + grade only — never generative edits, never invented text about the product.
- **Deliver 3 variants** at different tempos/vibes, and a **`_mute` copy of each** (no audio track). The mute copies are how the user legally attaches a licensed trending sound in the app.
- Latin filenames with a numeric prefix (`01_reveal_soft.mp4`), plus a short notes file in the user's language. This user's pages are Persian — write the notes in Persian, and never invent their brand name, handle, or contact details.
- If a folder the user mentions for reference examples is empty, say so once and proceed on genre knowledge rather than blocking.

## Procedure

1. **Probe before planning.** ffprobe every file for codec, duration, frame rate, and **`stream_side_data=rotation`** (see references; phone clips lie about w/h). Confirm what the subject actually is by looking at the media — do not infer a product from its filename.
2. **Map the footage.** Build a per-file contact sheet (`-vf "fps=1,tile=5x6"`, plus `drawtext` timestamps) and pick in/out points from it: which seconds are the wide shot, the orbit, the macro detail, and which are soft or motion-blurred. Rank shots as openers (macro texture hooks best), reveals (full product), and tails.
3. **Research current trend audio before choosing the vibe**, since "trending" is a moving target. Two pages that rank this week's audio by new-reel count: `https://virlo.ai/data/trending-songs-on-instagram` and `https://newengen.com/insights/instagram-trends/`. If the search tool returns 403, `https://lite.duckduckgo.com/lite/?q=...` returns parseable HTML to a plain `urllib` fetch. Report the trend names to the user — but see the licensing rule next.
4. **Do not bake licensed audio into the export.** Trending songs are licensed; Instagram mutes or limits reach on reels that carry them as exported audio, and business accounts lose access. Put an original or royalty-free track in the file, ship `_mute` versions, and tell the user which trend to attach in-app. Frame tracks at common trend BPMs (~90 slow, ~120 house, ~140 trap) so a swapped-in sound still lands near the cuts.
5. **Plan the timeline in beats, not seconds.** `beat = 60/BPM`; shot *n* starts at `beat_n * spb`. Fast reel: 1-2 beats per shot; slow/cinematic reel: 2-4 beats. Give the first 2 seconds a texture shot and land the full-product reveal on the first drop.
6. **Pre-render each shot to a full-size clip with its motion baked, then composite transitions.** Never build one giant filter graph: per-shot renders are resumable and let the compositor stay cheap. Overlap model — transition between A and B has length `T`; B starts at `beat - T/2` and A ends at `beat + T/2`, so the transition's *midpoint* is exactly on the beat. Transition lengths 0.16-0.35 s (fast), 0.25-0.5 s (slow).
7. **Transitions that read as current:** flash, warm light-leak, directional whip with motion blur, RGB-split glitch, blur dissolve, luma wipe — plus a baked punch-in (scale ramp `*(1+k*exp(-t*7.5))`) on drop shots. Recipes and the exact formulas are in `references/ffmpeg-motion-and-transitions.md`. Grade once at encode: mild bloom (screen-blend a blurred copy), contrast ~1.05, saturation ~1.06, vignette, light film grain.
8. **QC numerically first, visually second.** Extract frames and tile them, but confirm motion with a mean-absolute-difference between first/last frame — **vision models routinely call two clearly different frames "identical"** when shown downscaled tiles. Then verify the final file: duration, fps, pixel format, and that audio is present where it should be and absent in `_mute`.
9. **Smoke-test the whole pipeline on a 2-second, 2-shot mini-clip with the exact final filter chain before rendering any full reel.** `-preset slow` plus gblur plus grain on ~1000 frames takes minutes; never let first-run discovery be gated behind a full render.

## Landscape source → vertical Short

When the source is 16:9 (gameplay, screencast, screen recording), do **not** center-crop to 9:16 — it discards about two-thirds of the width and usually cuts the action out of frame. Composite instead: the frame becomes a 1080×608 panel sitting on its own blurred, darkened cover.

```
[0:v]split=3[fg0][bg0][gl0];
[fg0]scale=1080:608[fg];
[bg0]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,gblur=sigma=32,
     eq=brightness=-0.24:saturation=1.1:contrast=1.08[bg];
[gl0]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,gblur=sigma=24,eq=brightness=0.05[glow];
[bg][glow]blend=all_mode=screen:all_opacity=0.16[l1];
[l1][fg]overlay=0:656,<captions>,format=yuv420p[v]
```

Text zones that stay clear of the panel: title `y=170`, sub `y=470`, stamps `y=1380`, footer `y=1790`, credit `y=1860`. A top retention bar (`drawbox x=0:y=0:w='1080*t/TOTAL':h=7`) reads as an official Short and costs nothing.

## CapCut moves worth reproducing in ffmpeg

Two 2026 Shorts tutorials that keep showing up in this niche, decoded to steps and to what ffmpeg needs:

**Smooth reverse** (`@XJ_EDITS`, 1.1 M views). CapCut path: Speed → Curve → Custom, delete the three
default dots, set first dot **5x** and last dot **0.1x**, enable *smooth slow-mo* (better-quality ramp);
keyframe the clip start and end; Transform → Advanced zoom the last key to **125 %**, X **40**, Y **60**
(off-centre so the push-in drifts, not just scales); duplicate the clip, **reverse the duplicate**; put
the Speed graph on *mirrorable* and set **cubic in** on the first clip and **cubic out** on the second so
the speed at the join matches. ffmpeg equivalent: `[0:v]split[a][b];[b]reverse[r]` then concat, with the
ramp baked as `setpts` pieces (slow half ≈ `setpts=3*PTS,fps=60`, fast half ≈ `setpts=PTS/4`) and the
zoom as a crop-size-at-init + animated `x/y` drift (`x='(iw-ow)/2+12*sin(PI*t/T)'`) — crop **w/h cannot
animate**, so pre-crop per half and scale back up.

**Anime text splash cover** (`@BeryEdits`). Add a black still; Text + modern font, size up, stretch the
text layer to the clip length; Animations → *swimming splash* at **3 s**; keyframe where the animation
ends, shift the text right (auto-keyframe), then at the end zoom the text until its white glyph area
covers the whole screen; apply **cubic in** between the last keyframes; export, then open a new
project, put the main video on the timeline and the exported cover as an overlay, and transition with
Splice → *slide*. ffmpeg equivalent: render the cover as PNG frames (PIL, glyph mask growing/sliding),
concat over the first N s of the body, or overlay the text layer with `scale`+`overlay` and a per-frame
offset; the white-covers-screen beat is just the glyph mask scaled past frame size at the cut point.

The **4 cuts every editor should know** (`@JamieFenn`, 1.2 M views) are the vocabulary to plan with
before touching ffmpeg: **hard cut** (no transition, scene change), **J-cut** (next clip's audio starts
before its picture — the single cheapest way to make a montage feel professional: `adelay`/`atrim` the
incoming track 6–12 frames early), **match cut** (cut on a shared shape/colour/object between shots),
and **cut on action** (cut mid-movement so the motion hides the splice). Reels that feel choppy almost
always cut on static frames instead of on action.

## Pitfalls

- **Film grain destroys compression.** `noise=alls=6:allf=t` with `-crf 17` produced a 31 Mbps file (149 MB for 38 s) because grain is incompressible per-frame noise. `noise=alls=3` at `-crf 20` gives the same visual texture at ~13 Mbps. Budget the bitrate before choosing a grain amount.

- **ffprobe w/h is pre-rotation.** A phone clip reporting 1920x1080 with `rotation=-90` is already vertical 1080x1920. Cropping "landscape" 9:16 windows from it destroys the framing.
- **ffmpeg `crop` w/h are evaluated once at init** — `t` in the w/h expression fails with "Error when evaluating the expression". Only x/y are per-frame. Animated zoom must go through `zoompan` (video) or per-frame PIL resize (stills).
- **`zoompan` stretches whenever `s=` aspect differs from input aspect.** Pre-crop or pre-scale to the target aspect first; upscale ~2x before zoompan to hide its integer coordinate jitter.
- **`-vsync` no longer exists in ffmpeg 9** — use `-fps_mode passthrough` for frame extraction.
- **Native binaries here cannot open MSYS paths** (`/tmp/...`): pass `C:/...` forward-slash native paths to ffmpeg, Pillow, and node.
- **Pillow refuses huge images** unless `Image.MAX_IMAGE_PIXELS = None` is set; the user's "12240x16320" photos are usually 4x upscales of ~3060x4080 — downscale with LANCZOS and a gentle unsharp rather than treating the pixels as real detail.
- **Don't claim the held frames "look the same" from a contact sheet alone.** Numeric diff, then look.
- **Audit every pre-rendered shot with a Laplacian-variance scan before compositing.** Whole source segments are unusable: one clip here was out-of-focus (lapvar 5-22) for its first 5 s and sharp (600-980) only around 12-15 s. Profile each source at 0.5 s steps, then pick in-points from the sharp window — a contact sheet at thumbnail size hides this.
- **A long ffmpeg you feed through `stdin` must never also use `stderr=PIPE`.** The 64 KB stderr buffer fills, ffmpeg stops reading stdin, and the whole render hangs forever with no output. Send stderr to a `*.log` file and read it only on failure.
- **Pass `-y` on every piped encode.** Without it ffmpeg asks "overwrite?" *on the same stdin carrying the raw frames*, consumes a frame as the answer, and exits.
- **`blend` and `gblur` negotiate to YUV unless forced otherwise** — a YUV screen-blend bloom injects a strong magenta cast (green channel 12 points low). Wrap the bloom in `format=gbrp` … `format=yuv420p`.
- **`vignette` + `eq=contrast` together destroy shadows.** Even `vignette=angle=PI/12` halves median luma; stacked with contrast it crushed 12% of pixels to black. Verify the grade by measuring luma percentiles and R-B/G-(R+B)/2 against the source frame, not by eye on a thumbnail.
- **Whip-pan shifts must pad with `mode="edge"`, never zeros.** Zero-fill shows as a hard black seam at the cut line; feather the seam over ~90 px and grey-step across it should be <2 code values.
- **Synthesized music is only numerically verified.** If you generate a track, its spectral balance and loudness are checkable but its musicality is not — say so to the user instead of asserting it sounds great.

## References

- `references/ffmpeg-motion-and-transitions.md` — rotation, per-frame motion, the shot render commands that work, transition math and formulas, encode settings.
- `references/music-for-beat-sync.md` — licensing workflow, loudness targets, and the numpy synth recipe for an exact-BPM track.

## Do not hand-roll what already exists here

This skill is the **judgement** (the numbers, the output contract, the ffmpeg traps). Three installed skills do the mechanical parts better than a fresh script:

| Skill | Use it for | Entry point |
|---|---|---|
| `pro-video-director` | the decision layer *before* rendering: formal vs fun mode, then a written `edl.json` (roles, per-beat moves, SFX times, banned moves) | its `SKILL.md` mode gate |
| `hermes-video-editing` | the toolchain: `python scripts/video_toolkit.py silence remove` / `scenes detect` / `enhance reframe` / `caption generate` (VAD silence cut, scene detection, smart reframe to 9:16, Whisper SRT), `audio_toolkit.py` for mixing/loudness | its `SKILL.md` quick-reference table |
| `remotion` | animated captions, title cards, data graphics that must be re-renderable — render the graphics layer, composite it over the ffmpeg cut | `library/remotion-best-practices/SKILL.md` |

Order: `pro-video-director` (mode + EDL) → `hermes-video-editing` (cut/caption/reframe) → the recipes here (transitions, grade, vertical composite) → `remotion` only for the graphics layer.
