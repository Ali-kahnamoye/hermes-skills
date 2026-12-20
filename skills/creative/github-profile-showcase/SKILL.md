---
name: github-profile-showcase
description: "Use when a GitHub profile or README must look premium."
version: 1.0.0
author: Hermes (distilled from neev_buildss reels, 2026-12)
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [github, profile, readme, branding, portfolio, svg]
    verified: "all image endpoints returned HTTP 200 from this host"
---

# GitHub profile showcase (a profile page that looks designed, not default)

## When to Use

The user wants their GitHub profile / repo README to look like the cinematic profiles on
Instagram/X (dark gradient header, typing line, animated stats), or asks "why does my profile look
empty" / "make my GitHub look good". Also use before publishing a project that will be judged by its
landing page.

## The one rule that makes or breaks it

A profile README only renders on the profile when **all** of these hold:

1. There is a repository named **exactly** the username (`<username>/<username>`).
2. It is **public** and contains `README.md` at the repo root.
3. The owner's profile has no other README conflict — the repo's README is injected under the avatar.

If any is false, nothing shows. Check with `gh api repos/<user>/<user>` — a 404 means the profile is
still the default gray page (that was the state of `<username>` when this skill was written).

## Anatomy of the look (in render order)

| Layer | What it is | Service | Notes |
|---|---|---|---|
| Hero | full-width waving gradient band with name + tagline | `capsule-render.vercel.app` | `animation=fadeIn`, `desc=` tagline, `fontColor=ffffff` |
| Typing line | one-line animated caption | `readme-typing-svg.demolab.com` | max 4 short lines; `theme=tokyonight` |
| About | 3-5 bullets, verbs first | plain markdown | no paragraph longer than 3 lines |
| Stack | icon row | `skillicons.dev/icons?i=…&theme=dark` | ~12 icons max, one row |
| Stats | 3 cards side by side | `github-readme-stats` (2x) + `streak-stats.demolab.com` | `bg_color=00000000` + `hide_border=true` keeps them floating |
| Work | 4-row table: project / what / stack | markdown table | link the repo, not the demo |
| Footer | inverted wave | `capsule-render` `section=footer` | same palette, reversed |

Verified endpoints (HTTP 200, `image/svg+xml`, from this host on 2026-12-17):

```
https://capsule-render.vercel.app/api?type=waving&color=0:0f2027,50:203a43,100:2c5364&height=190&section=header&text=<Name>&fontSize=62&fontColor=ffffff&animation=fadeIn&desc=<tagline>&descAlignY=72&descSize=18
https://readme-typing-svg.demolab.com?lines=A;B;C&theme=tokyonight&center=true&width=560&height=36&font=Fira+Code&pause=900
https://skillicons.dev/icons?i=py,rust,js,ts,sqlite,linux,git,docker,fastapi,react,android,bash&theme=dark
https://github-readme-stats.vercel.app/api?username=<user>&show_icons=true&hide_border=true&theme=tokyonight&bg_color=00000000&include_all_commits=true&count_private=true
https://github-readme-stats.vercel.app/api/top-langs/?username=<user>&layout=compact&hide_border=true&theme=tokyonight&bg_color=00000000&langs_count=8
https://streak-stats.demolab.com?user=<user>&theme=tokyonight&hide_border=true&background=00000000
```

Do **not** build on these two — they answered `402 Payment Required` when tested:
`github-profile-trophy.vercel.app`, `github-readme-activity-graph.vercel.app`. If a trophy wall is
wanted, self-host the action instead of hot-linking the public instance.

## Procedure

1. `gh api repos/<user>/<user>` — if 404, create the repo: `gh repo create <user> --public --description "profile"`
   (name must equal the username) and add a README.
2. Build the README in this order: hero → typing → about → stack → stats row → work table → footer.
3. Keep the palette to **one** gradient and one theme name (`tokyonight`) everywhere; mixed themes are
   what makes these pages look cheap.
4. Table links only to repos that actually exist and are public — a 404 in the first table row kills
   the whole impression.
5. Confirm every image URL returns 200 before pushing:
   `curl -s -o /dev/null -w "%{http_code} %{content_type}\n" <url>`
6. Push, then hard-refresh the profile **twice**: GitHub caches rendered READMEs and the stat services
   cache per-user images for minutes, so the first load can show blank cards.

## Pitfalls (all seen in the wild)

- **No JavaScript.** GitHub sanitizes `<script>`, `on*=` and most CSS. Anything animated must be an
  `<img>` served as SVG/GIF, or a committed `.svg` file referenced by relative path.
- **Dark/light both matter.** `bg_color=00000000` (transparent) + `theme=tokyonight` is the only
  combination that survives both GitHub themes without a white rectangle around each card.
- **Private contributions don't show** unless `count_private=true` **and** the stat service token is
  configured — otherwise the numbers look embarrassing next to a busy commit graph.
- **`cache_seconds` is not a fix for stale numbers.** Wait; do not hammer the endpoint with
  `?v=<random>` — GitHub caches the URL, so busting it locally does nothing for visitors.
- **A wall of badges is worse than none.** One icon row and three cards; badges belong in project
  READMEs, not on the profile.
- **Self-hosted assets beat hot-linked services** for anything the user will keep for years: commit the
  SVG into the profile repo and reference it  relatively (`./assets/hero.svg` **inside the profile repo**, not in this skill), because free endpoints
  get rate-limited (two of them already 402'd).

## Where the reel stops

The original reel (neev_buildss, "Comment Git") sells a *prompt*, not a service — the visual is a
hand-built README. Everything in this skill is the reproducible version of that result; when the user
wants the moving-hero variant, generate the hero as an SVG with an animated gradient
(`<animate>` on `stop-color`) and commit it as a file instead of hot-linking a web service.
