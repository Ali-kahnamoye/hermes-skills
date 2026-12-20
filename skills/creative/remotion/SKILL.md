---
name: remotion
description: Code-driven video and motion graphics with Remotion (React).
version: 1.0.0
author: Remotion (remotion-dev/skills) vendored by Hermes
license: Remotion License (see library/LICENSE.md / remotion-license)
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [video, remotion, react, motion-graphics, captions, animation, render, motion]
    category: creative
    related_skills: [pro-video-director, reels-video-editing, hermes-video-editing, claude-design, popular-web-designs]
    requires_toolsets: [terminal]
---

# Remotion — video as React code

Remotion renders MP4/WebM/stills from React components. Use it when the video is **built from data or must be pixel-exact and re-renderable**: animated captions, title cards, lower thirds, data/story explainers, product demos, dynamic decks, map animations — anything where ffmpeg filters would be a fight and hand-animating in an NLE would be redone next week.

Not for: cutting clips from existing footage, silence removal, beat-synced montage — that is `pro-video-director` + `hermes-video-editing`/ffmpeg. Use Remotion for the graphics layer and composite the ffmpeg-cut footage into it (OffthreadVideo), or render graphics as transparent overlays and burn them with ffmpeg.

## Entry point — read the router first

The upstream skill pack lives under `library/`. **Always start at `library/remotion-best-practices/GUIDE.md`**: it is the router that tells you which specialist to load for the task. Do not guess from memory; Remotion's API changes between minor versions and this pack is pinned at 4.x.

> Note: the pack was imported from upstream, which names its entry files `SKILL.md` and some of its cross-links say `REFERENCE.md`. On disk here every entry file is `GUIDE.md` — map the link name, don't conclude the file is missing.

```text
library/
  remotion-best-practices/   router + 128 rule/reference files (version 4.0.549)
  remotion-create/           scaffold a project/composition
  remotion-markup/           markup, animation, effects, matting guidelines
  remotion-captions/         transcribe → Caption[] JSON → animated word captions
  remotion-elements/         npx remotion elements use <library> (titles, charts, caption styles)
  remotion-interactivity/    keep layers/timing/styles editable in Studio
  remotion-maps/             Mapbox/MapLibre/GeoJSON routes, markers, 3D flyovers
  remotion-multimedia/       Mediabunny: trim/crop/metadata in the browser
  remotion-render/           mp4/still/OTIO export strategy
  remotion-saas/             build a product around Remotion
  remotion-studio/           preview server
  remotion-docs/             how to find current docs (use before inventing APIs)
  remotion-license/          company licence questions, seats, members
  remotion-upgrade/          upgrade packages safely
```

## Workflow that survives

1. **Router → specialist.** Load `library/remotion-best-practices/GUIDE.md`, then only the one or two specialists it names.
2. **Scaffold or reuse.** `library/remotion-create/` for a new project (`npx create-video@latest`), or open the existing project — never rewrite files the user edited by hand.
3. **Preview early.** `npx remotion studio` as soon as the comp runs; the user steers from the preview instead of from your description.
4. **Captions as data, never baked text.** `library/remotion-captions/` — captions must be a `Caption[]` JSON array (`{text, startMs, endMs, ...}`), then styled per word. Whisper output from `hermes-video-editing` (`python scripts/video_toolkit.py caption generate in.mp4 -o subs.srt`) converts to that JSON.
5. **Render with the right codec.** `library/remotion-render/` — h264 for delivery, prores/mov for handoff to Premiere/AE, transparent WebM (`--codec=vp8 --pixel-format=yuva420p`) when the layer is composited in ffmpeg later.
6. **Verify numerically.** `ffprobe` the output: duration, fps, resolution, and that audio exists where expected. A green render log is not a correct video.

## Environment on this machine

- Node **v26.13.1** is on PATH (`C:\Program Files\nodejs\node.exe`), ffmpeg 9.0.1 at `~\AppData\Local\hermes\tools\ffmpeg-9.0.1-win32-x64\bin\ffmpeg.exe`.
- Chrome/Chromium headless must exist for rendering (Remotion downloads its own). First `npx remotion render` is slow — say so instead of timing out silently.
- Paths: pass `C:/...` forward-slash paths to node/npx; MSYS `/tmp/...` paths are not translated.

## Pitfalls

- **Never invent Remotion APIs from memory.** `library/remotion-docs/` explains how to fetch the current docs (page-suffix `.md` URLs are the machine-readable form).
- **`useCurrentFrame()` + CSS transitions don't mix** — animate from the frame value; a CSS transition renders as a jump in every frame because each frame is a fresh render.
- **Studio editability:** keep timing/layout values as props/`z.object` schemas (`library/remotion-interactivity/`), otherwise the user can't tweak in Studio and every change is a code round-trip.
- **Licensing:** Remotion is free for individuals/small teams, paid for companies over the threshold. If the deliverable is for a company, read `library/remotion-license/GUIDE.md` before shipping, and say the licence status to the user.
- **Rendering assets are not committed**: `public/` media must exist locally; a render that "works" for you with a cached file fails on a clean clone.
