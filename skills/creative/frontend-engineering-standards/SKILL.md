---
name: frontend-engineering-standards
description: Vercel-grade audit gates for UI code, React perf and deploy.
version: 1.0.0
author: Vercel Labs (vercel-labs/agent-skills) vendored by Hermes
license: MIT (see library/)
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [frontend, react, nextjs, accessibility, performance, guidelines, audit, vercel, deployment]
    category: creative
    related_skills: [impeccable, design-taste-frontend, claude-design, dogfood, playwright-qa]
---

# Frontend engineering standards (Vercel)

Code-quality counterpart to the taste skills. `impeccable` / `design-taste-frontend` decide whether it *looks* right; this decides whether the markup, a11y, perf and deploy are *correct*.

## Entry points under `library/`

| Need | Read |
|---|---|
| "review my UI", "audit accessibility", "check against best practices" | `library/web-design-guidelines/GUIDE.md` — the Web Interface Guidelines checklist; run it as a pass over real markup, item by item |
| React/Next.js slow pages, bundle size, re-renders, data fetching | `library/react-best-practices/GUIDE.md` (rules split across its own rule files) |
| Component composition, avoid prop soup | `library/composition-patterns/GUIDE.md` |
| Page/route transitions, shared-element animation | `library/react-view-transitions/GUIDE.md` |
| React Native | `library/react-native-skills/GUIDE.md` |
| Docs/prose voice | `library/writing-guidelines/GUIDE.md` |
| Ship it / preview deploy | `library/deploy-to-vercel/GUIDE.md` |
| Token-based CLI auth (CI, no browser login) | `library/vercel-cli-with-tokens/GUIDE.md` |
| Cut Vercel bill / slow routes | `library/vercel-optimize/GUIDE.md` |

## How to run the audit (the part that actually finds bugs)

1. Read `library/web-design-guidelines/GUIDE.md` in full — it is short and written as a checklist, not prose.
2. Get the **rendered DOM**, not the source: open the page in the browser (`browser_exec`), or read component files if it is a build-time artifact. Guidelines about focus rings, tab order, `aria-*` and hit areas are unverifiable from JSX alone.
3. Walk the checklist and write findings with `file:line` + the guideline item violated. A finding without a locator gets ignored.
4. Fix in priority order: keyboard/a11y blockers → layout/overflow → perf → polish. Do not bundle a taste redesign into a compliance pass.
5. Re-run the same checks after fixing and report which items now pass. "Fixed" without a re-check is a guess.

## Deploy caveats

- Deploys need `VERCEL_TOKEN` (or `vercel login`). Never guess credentials; if the token is missing, stop and ask — a failed deploy attempt is noise, and a deploy is an external side effect.
- `library/vercel-optimize/GUIDE.md` asks you to collect metrics first and only investigate **metric-backed** candidates. Respect that: no recommendations from vibes.
