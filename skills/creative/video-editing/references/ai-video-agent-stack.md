# The Claude-Code video stack (5 repos + 6 skills), verified 2026-12-13

These are the free repos a 23 k-view Short (Nick Automates, `youtube.com/shorts/21sQxFDkwTc`) recommends
to turn a coding agent into a video studio. Links and install facts were checked against the repos; the
value for Hermes is the *pipeline idea*, not the Claude-specific tool names.

| Repo | What it actually is | Use it for | Install / entry |
|---|---|---|---|
| **OpenMontage** `github.com/OpenMontageInc/OpenMontage` | agentic production system: 12 pipelines (animated explainer, documentary montage from free archives, Shorts-from-reference…), 100+ tools, 700+ production-knowledge files | topic → finished video end-to-end; builds a CLIP-searchable corpus from Archive.org/NASA/Wikimedia/Pexels and cuts real footage | `git clone`, then drive from a coding agent; heavy, needs API keys for TTS/image models |
| **Lemo-Opuscar** `github.com/lemomo-ai/lemo-opuscar` | 99 code-made film styles (whiteboard → cartoon → anime), each a `STYLE.md` prompt + a demo film rendered entirely in code (no video model) | styled explainers/Reels where the look is the product; steal the STYLE.md idea even without Claude | skill install per repo README; 3 styles need an image generator |
| **Remotion** `github.com/remotion-dev/remotion` | React-based programmatic video (animated text, charts, transitions) | graphics layer: captions, counters, title cards that must re-render | already covered by the local `remotion` skill |
| **Earshot** `github.com/Leonxlnx/earshot` | sound effects for coding agents: 922 designs in 384 families, all **rendered in code, CPU-only**, plus a listening timeline | SFX at exact sync points without sample-hunting: `earshot make "a soft success sound" -o success.wav`, `earshot sfx <id>`, `earshot kit` for a whole film, `earshot timeline file.wav --video film.mp4` | `pip install "earshot @ git+https://github.com/Leonxlnx/earshot"` (PyPI name is a different project) |
| **VideoLingo** `github.com/Huanshere/VideoLingo` | dubbing/translation pipeline: voice clone, translate, word-level subtitles | localise a finished video into other languages with burned subs | follow repo install (Python + models) |

Six-skill animation pack (Nilo Minihan, 166 k views): `github.com/maverickmaltin/claude-animate-skills`
— `/zachdfilms` (3D what-if explainer), `/minimal-graphics`, `/stick-figure`, `/breakdown` (product
exploded view), `/map-route` (3D map with animated route), `/graph` (self-building chart). Each is a
`SKILL.md` + scripts that render a **1080x1920 MP4** with Playwright/ffmpeg; install into `~/.claude/skills`
or upload in the Claude app. `zhuyansen/awesome-claude-video-skills` indexes 180 such repos with security
grades — start there before installing anything random.

## How this maps onto our pipeline

1. **Style first, footage second** — the Lemo idea (one `STYLE.md` per look) is the cheapest upgrade: write
   the style once, reuse it for every Reel. Keep ours in the skill, not in a foreign folder.
2. **Earshot's sync discipline** beats stock whooshes: ask for the exact sound, place it at the measured
   cut time (our beat grids already give the frame), and verify with `timeline` rather than by ear.
3. **OpenMontage is the right reference for "idea → full video"**, but for this user's LoL content a
   deterministic ffmpeg pipeline (see `lol-clip-montage` + `reels-video-editing`) is faster and verifiable.
   Reach for OpenMontage only when there is no footage at all.
4. **Do not wire their MCP servers or Claude plugin marketplaces into Hermes** — run the CLI-level tools
   (ffmpeg/remotion/earshot) directly; the agent-host glue is the part that does not port.
