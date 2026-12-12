---
name: flux-image-prompting
description: FLUX image/video prompting, edits and BFL API jobs.
version: 1.0.0
author: Black Forest Labs (black-forest-labs/skills) vendored by Hermes
license: see library/LICENSE
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [image, flux, bfl, prompting, t2i, i2i, inpainting, video-generation, product-ads]
    category: creative
    related_skills: [comfyui, canvas-design, claude-design, dream-loop, reels-video-editing]
---

# FLUX prompting and generation (Black Forest Labs)

Upstream skill pack vendored under `library/`. Use it whenever the job is "make or edit an image (or a short video) with FLUX" — prompt writing, image-to-image edits, typography, product ads, keyframe/continuation video, and the BFL HTTP API.

## Routing table (from the pack's own routers)

| Job | Read |
|---|---|
| Any general image prompt / edit | `library/flux-image-best-practices/GUIDE.md` (rules/ subdir has 11 topic files) |
| Talking to the API: submit, poll, download, webhook | `library/bfl-api/GUIDE.md` |
| A general video request | `library/flux-3-video/GUIDE.md` (router) |
| Diagnose/repair a video brief before spending credits | `library/flux-3-prompt-doctor/GUIDE.md` |
| One standalone text-to-video shot | `library/flux-3-cinematic-inserts/GUIDE.md` |
| Video from supplied images or existing video | `library/flux-3-keyframes-continuation/GUIDE.md` |
| Dialogue, voiceover, ambience, music timing | `library/flux-3-audio-dialogue/GUIDE.md` |
| Period/archival look | `library/flux-3-archival-formats/GUIDE.md` |
| Submit/poll/validate a FLUX 3 job | `library/flux-3-generate/GUIDE.md` |
| A finished product ad with voiceover | `library/flux-3-product-ads/GUIDE.md` |

## Core rules (the ones that change output quality)

1. **No negative prompts.** FLUX ignores them. Describe the positive state instead ("an empty street at dawn", not "no people").
2. **Prose, specific, physical.** `[Subject] + [action] + [medium/style] + [setting] + [lighting] + [camera/technical]`. Lighting is the single biggest lever.
3. **Quote text exactly** — `a shop sign reading "TEHRAN"` — and prefer `FLUX.2 [flex]` when text matters.
4. **Hex colour with a word**: `#0B3D91 navy`. Naming the colour without the hex drifts.
5. **Editing:** pass the source image as `input_image` to `FLUX.2 [pro]/[max]`; inpainting/object removal is `FLUX.1 Fill`. Multi-image style transfer: `rules/multi-reference-editing.md`.
6. **Model choice:** klein = speed, pro = production default, max = quality + grounding search, flex = typography, dev = local weights.

## Credentials and cost

- Everything except `dev`/local is a **paid BFL API** call. Check `BFL_API_KEY` (or `BFL_API_KEY` in the environment/config) before promising an image; if it is missing, say so and offer the local alternatives: `comfyui` skill (local diffusion, free) or `flux-2 [dev]` weights if already downloaded.
- Never fabricate a generated image. If the key is absent, the deliverable is a prompt + the exact curl/python call, not a picture.

## Working with this user's taste

- Persian/RTL text in images renders unreliably even on flex. Generate the artwork without text and add text in HTML/Canvas (`canvas-design`) or Pillow — then the typography is actually correct.
- For Instagram/reel stills: render 1080×1350 or 1080×1920 and keep the subject inside the safe area, then hand off to `reels-video-editing`.
- Keep prompt → output pairs in a `prompts.md` next to the images; regenerating a look is impossible otherwise.

## Pitfalls

- **Don't paraphrase a rule file from memory.** `rules/` files are short; read the one that matches the job.
- **"Enhance prompt" changes the shot.** The API's prompt-enhance step can move the camera and the subject; if the user needs an exact frame, turn it off in the request and say so.
- **Polling jobs:** async endpoints return a URL + polling URL; never block the conversation on a 90-second video job without telling the user what you are waiting for.
