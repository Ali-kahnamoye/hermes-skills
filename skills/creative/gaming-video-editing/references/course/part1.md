# Part 1 — Notes (0–2930 s)

## Section order
1. 0:00 Course intro (no technique)
2. 2:15 Installing DaVinci Resolve
3. 5:26 First project, UI tour
4. 7:25 Import, navigate timeline, layout
5. 11:34 Cutting / trimming
6. 16:07 Fades & transitions
7. 21:47 Saving
8. 23:00 Linking/unlinking clips, audio-only cuts
9. 25:45 Keyboard shortcuts
10. 29:45 Keyframes & animation
11. 39:55 Keyframed zoom / hold keyframes
12. 44:29 Overlays, tracks, drop shadow, titles (cuts off)

## Software setup (2:15)
- **DaVinci Resolve** (free) by Blackmagic Design — "good enough for professionals". Version 19 at recording; versions change ~every 6–12 months but layout/buttons stay near-identical.
- Install: download zip → extract → run installer → **leave options on default** (do NOT tick Fairlight) → next/accept/install. Launch → choose **"not quick start"** → **New Project** → name → Create.
- Bottom of screen: **Edit tab** for editing.

## Workspace & navigation (5:26–11:00)
- Panels: **Media Pool** (left), source preview, **Viewer** (right), **Timeline** (bottom).
- Default layout restore: **Workspace → Reset UI Layout** (do this to follow tutorials click-by-click).
- Drag panel edges to resize; **click a panel's name/tab to toggle it off/on** and reclaim space (media pool, effects, inspector all behave this way).
- Lag on weak PCs: **Playback → Timeline and Playback Resolution → Half or Quarter**. Viewer looks blurry, **export renders back at full quality**.
- Navigate with the **playhead** (red line) — click the ruler to jump (e.g. to 1:30). Zoom with the **+/−** buttons; zoom around playhead position.

## Cutting (11:34)
- **Razor/blade tool** → click to split; **arrow tool** to select; right-click → **Delete Selected**. `Ctrl+Z` to undo.
- **Ripple close:** after deleting, drag the following clip left until it **snaps**.
- **Faster trim (no tool switch):** with arrow tool, **hover the clip edge** → drag inward/outward to shorten or extend. Replaces cut→delete→drag with one drag. Works at head and tail.
- Use it to kill **silence at the very start** so the video opens mid-speech, and to remove **dead air / "forgot what I'm saying"** gaps mid-take.

## Fades & transitions (16:07)
- **Manual fade:** hover top corner of a clip → drag the **white handle** inward ~**20 frames**; do the same on the adjacent clip → fade out/fade in. Same trick on the **audio clip** to smooth janky audio at cuts. Use for intro-clip → main-video seams; skip for tiny silence trims (makes the cut obvious).
- **Transitions:** **Effects library → Toolbox → Video Transitions** → drag onto the cut (white box appears). Examples used: **Dip to Color Dissolve**, **Cross Iris** (demo only), **Blur Dissolve** (the usable one). Right-click a transition → delete.
- **Resize a transition** by dragging its edge — longer = slower/softer; recommended to make it **very short** so it reads as a smooth blend, not an effect.
- **Audio transitions:** **Audio Transitions → Cross Fade at 3 dB** for seamless audio joins.

## Saving (21:47)
- **File → Save Project**. Project reappears in the Project Manager on relaunch.

## Link / unlink (23:00)
- Select clips → right-click → **Link Clips** (uncheck) → video and audio now select/cut independently.
- Workflow to hide a cut on screen: **split audio only**, delete the silent audio, drag audio to close the gap, trim the video tail to match. Viewer shows continuous footage while dialogue is tightened — invisible edit.
- Re-link: select all → right-click → **Link Clips**.
- Principle: **record every source on its own track** — face cam, gameplay, desktop audio, mic, friends' audio.

## Keyboard shortcuts (25:45)
- `Alt`/`Option` + **scroll** = zoom timeline (replaces +/−).
- `Space` = play/pause.
- **Left/Right arrow** = step **one frame** (his custom keys: `W` / `E`) — for frame-accurate cut placement on waveform starts.
- `S` = **split at playhead** (no razor tool).
- `Delete` / `Backspace` / `D` = delete selected clip; **press again on the empty gap** = ripple delete and auto-join.
- `Alt`/`Option` + click a clip = select **only that track** (video or audio) for cutting/deleting without unlinking first.
- Rationale: hundreds of cuts × extra clicks = hours; cut click count wherever possible.

## Keyframes (29:45)
- **Inspector → Transform** (click transform box to get handles). Click the **diamond** beside a parameter (e.g. Position) to arm keyframes.
- Set a keyframe at start, move playhead, change value → program **auto-interpolates** everything between (red curve in keyframe graph).
- **Speed = keyframe spacing:** keyframes at **0 s and 10 s** = 10-second move; move the end keyframe to **5 s** = twice as fast.
- Diamond turns **red** when playhead sits on a keyframe; **click a keyframe to delete it** (value snaps back).
- **Graph icon** (two white dots) visualises keyframe positions.
- Stack parameters: **Zoom** (type values, e.g. **0.2 → 0.4**) + **Rotation Angle** (spin) + Pitch/Yaw, all animated simultaneously. Keyframes underpin "30–40% of video editing".

## Keyframed zoom & hold keyframes (39:55)
- Zoom-to-detail: Zoom keyframe at start (fully out) → a few **frames** later (arrow keys) add second Zoom keyframe and scale up → **also add Position keyframes** and drag the **X axis** to centre the subject.
- **Cheat code:** click the **arrow next to the parameter name** to jump the playhead to its first keyframe.
- **Double-click the parameter label** (Position, Zoom) to reset it to default.
- **Hold keyframes:** if you only key zoom-in and zoom-out, the program keeps interpolating and drifts out slowly. Fix: add a **pair of identical keyframes** (same zoom + position) to hold the framing, then a second pair to animate back out. Rule: **two keyframes with different values always animate the space between — add a hold keyframe to freeze it.**

## Overlays (44:29)
- **Right-click timeline → Add Track**. Tracks stack like Lego: **highest track renders on top**.
- Free transparent assets: Google Images → search `red arrow transparent` → **Tools → Color → Transparent** → save image → drag onto the new track.
- Animate overlays with the same keyframes (position + rotation) to point at UI elements (e.g. health bar).
- **Drop shadow** for legibility (light overlay on light background): **Effects → Filters → search "shadow" → Drop Shadow** → drag onto the clip. Tune in **Inspector → Video → Effects → OpenFX**: **strength, angle, distance**.
- **Titles:** left panel **Titles → "Text Plus"** (segment ends here).