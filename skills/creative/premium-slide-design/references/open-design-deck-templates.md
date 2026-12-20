# open-design deck templates (58+ HTML/PowerPoint-grade deck starters)

Source: `https://github.com/nexu-io/open-design` → `design-templates/<name>/` (each is a `SKILL.md` + `example.html`, some with assets). 39 MB total, so it is **not** vendored into this skill — clone on demand:

```bash
cd "$LOCALAPPDATA/Temp" && git clone --depth 1 https://github.com/nexu-io/open-design.git
# then copy a single template dir you actually need, e.g.
cp -r open-design/design-templates/html-ppt-taste-editorial ~/project/deck/
```

Use them as **visual vocabulary**, not as the deliverable: read the template's `SKILL.md`, steal the palette/type/grid decisions, and build the deck with `microsoft-office`/`python-pptx` (see this skill's Implementation Notes) or as HTML following the rules in this SKILL.md.

## The deck-relevant ones

| Template | Look |
|---|---|
| `html-ppt` | base 16:9 HTML deck system (8.7 MB, has `scripts/`, `templates/`, `references/`) — the one to read first if you build HTML decks |
| `html-ppt-taste-editorial` | warm cream, serif display + grotesque body, hairline rules, mono meta — the "expensive magazine" look |
| `html-ppt-taste-brutalist` | charcoal CRT-terminal telemetry, white-phosphor mono, hazard-red accent |
| `html-ppt-pitch-deck`, `html-ppt-product-launch` | startup pitch / launch narrative structures |
| `html-ppt-weekly-report`, `html-ppt-tech-sharing`, `html-ppt-course-module` | corporate/教学 decks |
| `html-ppt-presenter-mode-reveal` | reveal.js presenter mode (notes on a second screen) |
| `html-ppt-graphify-dark-graph`, `html-ppt-knowledge-arch-blueprint`, `html-ppt-hermes-cyber-terminal` | dark technical/graph-heavy |
| `html-ppt-zhangzara-*` (30+ variants) | a Swiss/international↔editorial↔retro family: `monochrome`, `cobalt-grid`, `editorial-tri-tone`, `retro-windows`, `biennale-yellow`, `vellum`, `mat`, `coral`, … |
| `html-ppt-xhs-pastel-card`, `html-ppt-xhs-white-editorial` | Xiaohongshu card-style slides |
| `simple-deck`, `kami-deck`, `guizang-ppt`, `replit-deck` | shorter, content-first decks |
| `open-design-landing-deck` | deck that doubles as a landing page |

## Non-deck templates worth knowing (`design-templates/`)

`dashboard`, `finance-report`, `dcf-valuation`, `ib-pitch-book`, `clinical-case-report`, `eng-runbook`, `docs-page`, `email-marketing`, `invoice`, `pricing-page`, `saas-landing`, `waitlist-page`, `social-carousel`, `image-poster`, `magazine-poster`, `video-shortform`, `live-dashboard`, `trading-analysis-dashboard-template`, `team-okrs`, `pm-spec`, `hr-onboarding`, `mobile-onboarding`, `gamified-app`, `webgl-experience`, `motion-frames`, `sprite-animation`.

## How to choose without browsing all 58

1. Ask one question: **formal/academic, pitch/launch, technical, or editorial/creative?** That narrows to 4-6 templates.
2. Match the *ground* to the room: projector rooms kill cream-on-white decks — pick the dark or high-contrast variant instead.
3. Persian/RTL: take the grid, palette and type scale only; mirror the layout and keep fonts per `persian-seminar-deck` (Latin template fonts rarely carry Persian glyphs).
4. Never ship a template's placeholder copy or stock photos as if they were the client's.
