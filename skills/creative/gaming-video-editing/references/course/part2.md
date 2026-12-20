# Part 2 — Course Notes (2933–6715 s)

## Section topics in order
1. Making overlays/text stand out (2 933–3 590)
2. Video overlays via green screen / Delta Keyer (3 596–3 811)
3. Vocal EQ clean-up in Fairlight + presets (3 819–4 135)
4. Core audio editing: levels, keyframes, normalization, music, SFX (4 142–5 098)
5. Render/export (Deliver page) (5 108–5 259)
6. Full real edit walkthrough, start to end (5 305–6 715)

## 1. Overlay legibility (Resolve Edit page)
- **Stroke**: select text → shading tab → **"Shading 2"** → enable checkbox (defaults to red outline) → color → set **black** → crank **thickness** to max. Works where drop shadow fails (light backgrounds, e.g. white clouds).
- **Darken background**: cut the footage above/below the text, select the background clip → **Video → Composite → Opacity** slider down. Text stays full brightness while background darkens (rate omitted).
- **Soften the change**: cross dissolve transition + drag clip edge handle for fade-in.
- **Blur background**: **Filters → Gaussian Blur**, drag onto background clip. Stack blur + opacity for maximum focus on text.
- **Camera Shake** (comedic, for screams/loud moments): **Effects → Filters → type "Camera Shake"** → drag onto text/overlay. Sliders: **Speed**, **Motion Scale** (aggressiveness), **Motion Blur**.
- **Adjustment layer** (apply one effect to many clips): Effects → **Adjustment Clip** onto a track *above* all target clips → apply effect (e.g. Gaussian Blur) to the adjustment clip only; everything beneath inherits it. Raw clips untouched.
- **Compound clip** (one keyframe/fade across many clips): select all clips → right-click → **New Compound Clip** → Create. Then keyframe transform (e.g. gradual zoom-in: keyframe at start, keyframe at end) or add fade in/out to the compound audio once.

## 2. Green-screen video overlays (Fusion page)
1. Select clip → **Fusion** tab → click the **MediaIn** node → **Shift+Space** (node search) → type "key" → **Delta Keyer** → **Add**.
2. **Eyedropper** → click-drag onto the **green** area (never the subject) and release.
3. Back on Edit page: green removed, subject overlaid. Green halo → adjust **Gain** slider in Delta Keyer (too far goes purple).
4. Position/resize the keyed clip freely.
- Source material: search YouTube/Google "<thing> green screen".
- Rainbow/pulse overlays with no green screen: just drop a clip on a higher track and lower **Composite → Opacity** so it tints the base footage.

## 3. Vocal EQ (Fairlight page)
- Select audio track in **Fairlight** → **Mixer** on → click **EQ** under the track → double-click to open.
- **Band 5** → right-click → **Cell Curve** option → drag to shape presence/clarity (no fixed values — voice-dependent, male vs female differ). Listen while dragging.
- **Band 6**: enable, drag left to roll off harsh high frequencies ("crispness" at top end).
- **Band 1**: enable, cut lows ("mud") — drag the curve down/around.
- **Save**: **+ (plus) → Add Preset → Create New Preset** → name it → OK. Re-apply via the preset dropdown so it isn't redone per video.

## 4. Audio fundamentals
- **Levels**: keep audio out of the **red** on the mixer; peaks crackle. Overall target: not much above **−3 dB**. Brief red is acceptable only for comedic screaming.
- **Clip gain**: hover the **white horizontal line** on the clip → drag up/down (dB, negative values attenuate).
- **Volume keyframes** (even out inconsistent delivery): **Alt+click** on the white line adds a red dot keyframe; add anchor keyframes at both ends of the section, then drag the middle keyframe up → gradual volume ramp. Same diamonds appear in **Inspector → Audio**.
- **Whole-track volume**: use the **Mixer** fader for that track (one change for all clips).
- **Normalize across clips**: select multiple audio clips (Alt-drag select) → right-click → **Normalize Audio Levels** → target e.g. **−6 dB** → **Normalize**.
- **New audio track**: right-click track header → Add Track → Audio → choose **Mono** (recommended; stereo lets one ear be louder).
- **Music**: YouTube Studio → **Audio Library** (copyright-free, monetizable) → preview → download → drag to a track → lower via white line/clip gain; keyframe for gradual builds.
- Choose music per emotion/moment (epic, suspense, silly) — multiple tracks, not one bed throughout.
- **SFX**: separate track from music (easier to find clips + independent mixer level). Types: (a) foley/exaggeration — impact smack, car crash, **whoosh** on overlays sliding in, **camera click** when a photo appears; (b) meme/jingle/voice-line; (c) atmospheric ambience.
- **Audio transitions**: drag clip edge for fade in/out; **Effects → Audio Transitions → Cross Fade** on a cut between two clips to avoid harshness.
- **Audio effects**: **Echo** effect for sarcasm/jokes → preset e.g. **Large Hall**.

## 5. Render (Deliver page)
- Drag the **in/out range handles** at the top of the timeline to render only a portion; **I** and **O** keys set in/out points.
- **Custom Export**: name → **Location** → **Export Video as MP4** (default is QuickTime) → codec **H.264** → **Resolution = Timeline resolution** → **Frame rate = timeline frame rate** (set automatically on import if you clicked "Change" on the import dialog).
- **Quality: Automatic → Best**. Use **High/Medium** if file size is a problem (slight quality loss).
- Skip Audio/File sections → **Add to Render Queue** → repeat for multiple exports with different names → **Render All**.

## 6. Real edit walkthrough — reusable workflow
- **New Project → Edit tab** → drag footage straight onto timeline → click **Change** to match project settings to the clip.
- **Rough cut pass 1**: cut only on the main talk track, place key B-roll/overlays/slides roughly. Purpose: learn the footage; tidy on a second pass.
- **Trim the prelude**: find the first usable line, ripple-delete everything before it, drag the rest to time 0.
- **Hide cuts with overlays**: cutting mid-sentence stumbles is easier when a slide/visual covers the frame at that instant.
- **Punch-in to disguise a cut**: select clip → **Zoom** → enlarge slightly and reposition up; cut to a punched-in take — "not perfect" but masks the jump.
- **Duplicate on timeline**: **Alt+click-drag** a clip to copy it (used constantly).
- **Paste to a specific track**: Ctrl+X / right-click Cut, then right-click → Paste into the target track.
- **Solid color patch**: **Effects → Generators → Solid Color** on a track above → change color to **white** → scale down and position to cover an unwanted word/artifact.
- **Insert sound crossfades on rough joins**: **Transitions → Cross Fade** at **0 dB** (referenced setting; volume compensation), then shrink its length; a small crossfade bleeds the previous word in and sounds natural.
- **Move the visual off the cut point**: if an overlay lands exactly on a cut, the mouth-closed→mid-sentence jump is visible; shift the visual a beat earlier/later to keep continuity.
- **Audio/visual sync principle**: show the graphic at the exact word it illustrates (e.g. a channel name when it's spoken); disjointed timing feels wrong.
- **Show progression, not a static slide**: duplicate the slide and animate the change (old item disappearing / new dot appearing) at the word that announces it.
- **Show, don't describe**: significant story items or hard-to-imagine things get an on-screen screenshot/clip.
- **Cut dead air but leave dramatic pauses** short enough to feel natural; pick takes where the speaker isn't reading a script (eye-line to camera).