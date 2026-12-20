# Measured pacing of the source tutorials

Method: one pass per file with `ffmpeg -vf "scale=320:-2,select='gt(scene,0.30)',showinfo"`, cut times
from `pts_time`, deduped within 0.2 s; shot stats from the gaps including the first and last shot.
This measures *shot changes*, which in talking-head tutorials equals cuts (plus a few graphics swaps).

| id | content | duration | cuts | cuts/min | median shot | mean | min |
|---|---|---|---|---|---|---|---|
| `Ormb3Z0QJVs` | memes | 11.5 min | 254 | **22.2** | **1.62 s** | 2.6 s | 0.08 s |
| `OkNKxw-IMGc` | top 1 % | 8.4 min | 152 | **18.1** | **2.43 s** | 3.3 s | 0.33 s |
| `JJtWqHJlUfI` | 10 techniques | 10.6 min | 159 | 15.0 | 2.70 s | 4.0 s | 0.20 s |
| `9Pn7uGmIU9E` | beginners | 8.7 min | 109 | 12.6 | 2.58 s | 4.7 s | 0.17 s |
| `Xsdq23-cfT4` | music | 9.0 min | 111 | 12.3 | 4.03 s | 4.8 s | 0.37 s |
| `jYqH0P4BwvI` | CapCut | 15.6 min | 129 | 8.3 | 3.83 s | 7.2 s | 0.23 s |
| `ja4dNhTR6iE` | cinematics | 11.9 min | 32 | 2.7 | 8.37 s | 22 s | 0.87 s |
| `sNjyOSADDxE` | 4 h course | 229 min | 296 | 1.3 | 6.93 s | 46 s | 0.27 s |
| `32LZg7c1yFc` | Resolve guide | 43 min | 15 | 0.35 | 42.9 s | 161 s | 1.2 s |

## How to read it

- The **entertainment-facing** videos sit at **8–22 cuts/min with a 1.6–4 s median shot**. The meme
  video is fastest because each meme insert is a sub-second shot.
- **Screencasts** (the Resolve guide, the course) are near single-take: 0.35–1.3 cuts/min. Do not use
  them as pacing references for gameplay edits; they are reference *knowledge*, not reference *rhythm*.
- **Cinematics** breathe: 2.7 cuts/min, 8 s median — long moves, hold the shot.
- For a montage/action block, the measured-good numbers live in `lol-clip-montage`
  (`references/v2-shock-edit.md`): 40 cuts in 37.7 s (≥1 cut/s), 2-beat shots at 1.15–1.3×,
  1-beat rapid block at 1.45×, then two 4-beat slow-mo shots at 0.55–0.6× before the climax.

## Practical target

- Long-form gaming video: **10–18 cuts/min overall**, with bursts up to 40–60/min in action and
  4–8 s holds around them. Median shot **2–4 s**.
- Shorts: **1–2 s per shot**, hook in the first 0.5 s, 15–35 s total.
- If a section has no cut for >6 s and it is not a deliberate cinematic hold or a dramatic pause,
  something is wrong.
