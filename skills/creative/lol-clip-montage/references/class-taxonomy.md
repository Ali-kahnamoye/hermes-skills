# Reference classes for LoL short-form edits

Measured from the user's own examples in `G:\lol video\example *` (Dec 2026). Classify every incoming
raw clip into one of these **before** cutting; the class decides aspect, caption style, pacing and music.

| Class | Example | Needs | Format | Text | Cut rate | Music |
|---|---|---|---|---|---|---|
| A · Role-main meme | `example content/ex01,03,05` | champion **splash art** | 9:16 / 16:9 with black bars | Impact, white or red, black stroke, bottom third | 1.3–1.9 /s | 87–131 BPM bright |
| B · Class legend / tier | `ex06` | role icons + splash art | 16:9 | vector icons + labels | 2.5 /s | 95 BPM |
| C · Voice-line meme | `ex02` | champion **voice lines** | 9:16 | one word per line synced to audio | 0.3 /s | ambient 87/175 |
| D · Caption gag | `ex04` | one funny shot | 9:16 | plain white caption | 0.1 /s | lofi 100–175 |
| E · Pro-player edit | `example introdution/ex07` | pro footage | 16:9 | big typography | 2.3 /s | cinematic 122 |
| F · Clip montage / playlist | `example 1v9/ex09` | gameplay only | 1:1 or 16:9 | watermark + bottom banner only | 0–0.6 /s | trap 80–95 |

Only **D** and **F** can be produced from raw personal gameplay alone. **A** additionally needs splash
art (class A can reuse the player's own gameplay of that role), **C** needs voice-line audio, **E** needs
pro material.

## One source file → many clips
A raw capture is never one clip. Rule used here: every verified event (multi-kill, ace, shutdown,
reconnect, victory screen) is its own clip candidate, plus one B-roll shot per file. A 60 s capture with
two aces and a mid fight yields 3 clips.

## Verified event vocabulary (what the OCR pass must confirm)
`PENTAKILL` · `QUADRA` · `TRIPLE KILL` · `DOUBLE KILL` · `ACE` · `GODLIKE` · `UNSTOPPABLE` · `RAMPAGE` ·
`LEGENDARY` · `shut down` · `has slain` · `Ace!` — the *first* frame of an episode is the kill (a banner
lingers 2–3 s at 2 fps). Reconnect screens (`Please wait`), `VICTORY`/`DEFEAT` cards and TFT HUD
(`Reroll / Lvl. 10 / Buy XP`) are class markers, not wasted frames.
