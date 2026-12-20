# @WayOfTheTempest short format — measured, not guessed

Six shorts from `youtube.com/@WayOfTheTempest/shorts` were downloaded (720p max without a PO token),
whisper-transcribed, frame-scanned, and probed with ffmpeg scene detection + low-band (40–160 Hz)
BPM estimation. This is what the format actually is, and how to rebuild it from the user's own captures.

## Measured structure (6 videos, 31–75 s)

| Layer | What the channel does | Numbers |
|---|---|---|
| Intro card | blurred gameplay frame + **centered rounded-square champion portrait with a thick white border** + 2-line headline above it + small watermark top-center | visible in frame 1 only; **gone by t=1.5 s** → card is ~1.0–1.2 s |
| Headline | Impact-class sans, all caps, **each word a different colour** (name red/white, claim yellow/blue), very thick black stroke | 2 lines, ~150–170 px at 1080 wide |
| Watermark | channel name top-center, small, white with a soft shadow | whole video |
| Body | **one continuous gameplay clip, full-bleed 9:16 crop**, HUD cropped at the bottom, zoomed so champions read at phone size | cut rate measured 0.06–0.21 cuts/s — punch-ins and occasional hard cuts, not a rapid montage |
| Captions | bottom-center, white/yellow, thick black stroke, 1–3 words (`"locked in again"`) | lower-middle, above the HUD strip |
| In-game banners | kept on screen — the real `ACE!` / `TRIPLE KILL` banner is part of the payoff | never recreated in post |
| Length | 31–75 s; the talked-over ones run long, the meme/highlight ones 30–60 s | |

Music (bass-band onset autocorrelation, speech present so treat as approximate): 81, 105, 161, 167, 172,
184 BPM → **half-time trap/phonk around an 80 BPM feel (160 BPM grid)**. Low-frequency ratio 0.18–0.32
of spectrum (bass-heavy), spectral centroid ~1.65–2.55 kHz. The one music-only clip (no speech) measured
81 BPM at RMS 0.51. **No track metadata is exposed** in yt-dlp info.json and the description has no
credits — do not claim a track name; describe the bed and synthesise one at 160 BPM.

Why it holds attention: frame 1 answers "who / what / why watch" (champion face + one claim), the card
never outstays ~1.2 s, the strongest moment plays immediately, the camera keeps moving via punch-ins so
there is no boring static shot, captions re-state the payoff in three words, and the watermark makes the
clip source-identifiable when reposted.

## Rebuild recipe (working code)

Project: `G:/lol-shorts-tempest/` — `build.py` (orchestrator), `make_cards.py` (PIL cards),
`music.py` (synth bed), output `out/TEMPEST_STYLE_v1.mp4` (1080x1920@60, 10.3 s verified).

1. **Pick the moment from OCR events, not vibes.** `G:/lol-montage-v3/events_raw.json` +
   `class_map.md` give per-clip banner times (e.g. c08 = Yone, SR, ACE at 16.5–17.0 and 21–24).
   Build the body from the contiguous slice that contains the strongest banner.
2. **Card background**: one frame at the kill timestamp → `gblur 22` + brightness 0.42 (PIL).
3. **Champion portrait**: DDragon splash `https://ddragon.leagueoflegends.com/cdn/img/champion/splash/<Champ>_0.jpg`,
   then a **face-centred square crop**. Face coordinates differ per splash: Yone base = x 56.5 %, y 12 %,
   crop side 22 % of image width. Find the face once with a vision check, hard-code it, keep the crop
   tight — the full-height crop reads as "back and sword", not a portrait.
4. **Card**: 660 px square, radius 36, 10 px white border, soft shadow, vertical center ~0.51 H;
   headline `CHAMP` white + `CLAIM` yellow at y≈300/470; `IGN` watermark 44 px at y=66.
5. **Body**: contiguous `trim` slices with zoom 1.00 / 1.14 / 1.06 / 1.20, crop `810/z × 1440/z` from the
   2304×1440 capture centred, `scale=1080:1920:flags=lanczos,setsar=1`, `eq=contrast=1.10:saturation=1.24`,
   0.05 s white flash in/out on every cut, vignette at the end of the chain.
6. **Captions**: `drawtext` Impact, fontsize ~118, yellow `0xFFD61E`, `borderw=10`, **y=h*0.62**
   (y=0.70 collides with the HUD/death timer); enable windows around the real banner times.
7. **Music**: 160 BPM half-time phonk — kick 0/1.5/2.5/3.5 beats, clap on 2 & 4, 16th hats + triplet
   roll, 808 root glide per bar (A1–F1–C2–G1), dark pluck stab; riser 0.4 s into the drop at the
   gameplay start, impact+crash on the drop and on each ACE, whoosh 0.16 s before micro-cuts.
   Mix music 0.95 + game audio 0.22, `loudnorm=I=-14:TP=-1:LRA=9`.
8. **Concat**: render intro/body/outro separately with identical params (1080x1920, 60 fps, yuv420p,
   same x264 settings), `-f concat -safe 0 -c copy`, then mux audio in a second pass.

## Pitfalls hit while building this

- **`zoompan` on a `-loop 1` image inflates duration** (1.2 s asked → 2.88 s rendered) and shifts every
  later cut. Feed `-framerate 60` and add `trim=duration=…,setpts=PTS-STARTPTS` after `zoompan`.
- **Odd crop sizes give a non-1:1 SAR** → `concat` fails with "parameters do not match … SAR 2528:2529".
  Always `setsar=1` after `scale`.
- **The champion portrait is the whole hook.** A crop that shows back/sword/sky reads as generic splash
  art; centre the mask on the face and let the card be tight.
- **Don't duplicate the game's own banner** with a giant caption in the same third; post captions live at
  0.62 H, the game banner sits higher.
- **Music is unverifiable by ear in this pipeline** — BPM/spectrum/loudness are checkable, musicality is
  not. Say that when reporting.
