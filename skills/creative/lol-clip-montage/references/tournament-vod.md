# Turning a tournament VOD into match clips

Verified on a 1 h 59 m Persian broadcast (`STG vs Inks`, 1280×720@60, **no audio stream at all**).
The same recipe works for any long spectator/stream capture.

## 1 · Map the VOD before cutting anything
Extract one frame every 45 s (`fps=1/45`) and Windows-OCR the lot. Classify each sample:
`STARTING SOON` / `BREAK` / `PAUSE` = pre-show, a `mm:ss` timer = in-game, an end-screen
(`VICTORY`, client menu) = after the game. In the measured VOD: 0–59 m pre-show, 59–97 m game,
97–119 m break — 69 % of the file yields nothing.

## 2 · No audio is normal — plan for it
Broadcast restreams often ship video-only. Check with
`ffprobe -select_streams a -show_entries stream=index` before writing any audio plan.

**Re-import the real cast from the original upload first.** The streamer's channel video
(`https://www.youtube.com/watch?v=<id>`, use `--oembed` to confirm title/channel) still has the
commentary. Download audio only (`-f 140/ba[ext=m4a]/ba/b`, ~116 MB for 2 h) and verify sync
without a reference track:
1. compare durations — a re-encode matches to <0.1 s, which already rules out a trimmed head;
2. correlate the cast loudness envelope (1 s RMS) against the motion-energy envelope over the game
   window for offsets −12…+12 s: a positive correlation at 0 with no better peak ≥5 s away means
   the timelines agree (measured 0.13 at 0, flat elsewhere);
3. confirm the result is speech, not just noise, with a 10 s ASR pass (`faster-whisper small`,
   `vad_filter=True`) — expect the broadcast language with high confidence.
Then re-mux each clip with `cast segment delayed by the card length`, normalise to RMS ≈0.055 and
limit at 0.95. Do **not** put a `loudnorm` pass on a 20 s clip: it trims the tail (measured −0.7 s)
and boosts the transition whoosh above the speech. Keep any whoosh at ≤10 % amplitude.

If the download 403s mid-file, retry with `-c` (resume) after ~2 min — the signed URL expires and the
IP gets bot-flagged when two yt-dlp processes run at once. `--cookies-from-browser firefox` makes
formats disappear (`Only images are available`) unless a JS challenge solver is present; the flag is
spelled `--remote-components ejs:git` in the docs but the tool itself asks for `ejs:github` — try both
before falling back to a plain no-cookie run, which is what finally completed the 116 MB file.

## 3 · Kill detection without audio or kill-feed OCR
The bottom strip of the spectator HUD (`crop=1280:130:0:590`) carries all ten players' KDA.
Extract it at **1 fps** over the game window and OCR it (`k_%05d.jpg` → one TSV).
Then, per frame, take every `\d+/\d+/\d+` triple and compute `sum(deaths)`; because OCR drops
players non-deterministically, keep a **monotone running max** and diff it — each +1 is a death.
Measured: 2060 frames → 27 death events / 38 deaths, matching the broadcast score.
Cluster deaths whose gap is ≤ 15 s into fight windows and rank by cluster deaths.

## 4 · Cross-check with motion energy
`fps=4,scale=320:-2,tblend=all_mode=difference,signalstats,metadata=print:key=lavfi.signalstats.YAVG`
(after `-v info`, or the metadata never prints) gives per-frame motion. Average over 15 s windows and
check that the top-motion windows agree with the KDA clusters — camera pans and replays also spike,
so agreement is the signal. Confirm the finalists on a 2×2 contact sheet with a vision model
(“live gameplay? fighting? anything blocking the view?”) before spending render time.

## 5 · Team card (the “which match is this?” opener)
`https://www.youtube.com/oembed?url=...&format=json` returns the real title and channel; the
`maxresdefault` thumbnail shows both teams' colours and emblems (here: purple crown for STG,
cyan crown for INKS). Rebuild the emblems as clean SVG in a 1280×720 HTML card and screenshot it
headless: `chrome.exe --headless=new --window-size=1280,720 --screenshot=card.png file:///…/card.html`.
Use LoL side names (**RED SIDE / BLUE SIDE**), never “purple side”.

## 6 · Clip format that reads as “professional clip”, not “chopped stream”
`1.2 s card (zoom 1.05→1.00) → hard flash (2–3 white frames) → ONE continuous segment`.
No internal cuts: a viewer must be able to follow the fight. Grade lightly (contrast 1.10,
saturation 1.18, gentle vignette, unsharp 0.6) — broadcast footage is already lit; heavy punch
reads as amateur. Keep a small persistent corner label (`STG vs INKS`, 26 px impact, 62 % alpha)
so every clip is self-identifying even without the card.

## 7 · Audio built from the death list
Music bed at the clip's own length (92 BPM trap, kick on 1/3, hats, 808 on the progression),
`whoosh` 0.4 s before the card ends, `crash` on the first fight frame, and one `impact` at
`CARD + (death_t − clip_start)` for every death inside the window. Fade 1.1 s tail, 80 ms head,
then `loudnorm=I=-14`.

## Pitfalls
- The kill-feed is often **not** where intuition says: this stream had the in-game score at the top
  centre and the streamer's chat over the left edge, so the HUD crop that worked was the bottom strip.
- `-v error` kills `metadata=print` output — always `-v info` for YAVG passes.
- Every clip needs its own soundtrack file: one shared bed desyncs the impacts after the first cut.
