# Part 3 — Live Full Edit (DaVinci Resolve) + Editing Mistakes (6717–10155s)

## Section map
1. 6717–7300 Rough-cut finishing, cutting filler words
2. 7300–7480 Sound design from source audio, punch-in planning
3. 7480–7620 Punch-ins, zoom/position keyframes
4. 7620–7790 Fixing harsh cuts, insert compositing + fades
5. 7790–8200 Exaggerating audience audio, mix levels, compound clips
6. 8200–8585 Eye-line alignment, punch-in consistency, fluff cutting
7. 8589–8870 Static-screen rescue, markers for reused SFX
8. 8909–9300 Audio keyframing for quiet lines, slide transition, text+drop shadow
9. 9505–9590 End fade, export (Deliver page)
10. 9631–10155 "Biggest editing mistakes" chapter (hook, over-editing, silences, J/L cuts, SFX variation, music, B-roll, text)

## Cutting & audio repair
- **Remove a filler word ("like")** [6789]: select the two clips on either side with **Shift+click**, join them, then apply an **audio transition (crossfade)** at the join — the raw join is audible, the crossfade "blends into itself."
- **Hide a jump cut under a screen change** [6941]: cut exactly where the new visual/word starts, and extend the outgoing clip until the mouth isn't closed mid-word before jumping [6967]. Check in the preview window for "mouth shut → mid-sentence" mismatches.
- **Harsh cut fix** [7621]: drag the clip edge out a few frames (a step/footstep completes) before reaching for a transition; optional very slight crossfade [8574].
- **Cut on the sound** [8699]: cut at the end of a spoken syllable rather than a clean frame gap — "sometimes cutting on the sounds makes it better."
- **Cut fluff/doubled sentence** [8526]: delete the repeated phrase, butt-join, then add a barely-there crossfade as insurance.
- **Volume keyframes** [7195]: hold **Alt + click** the volume line to add a keyframe. Match keyframe density to the real loudness curve — if the speaker drops volume fast then keeps dropping, add a third keyframe [7238] instead of one straight ramp.
- **Leveling quiet lines** [8909]: keyframe up at the start of the quiet phrase, add a second keyframe to **hold** the level, ramp back after [8924]; keyframe down over an unwanted noise (sniff) [8948].

## Reusing source audio as SFX
- **Applause/clapping** [7343]: **Right-click → Add Track → Mono track** [7401], drag the extracted audience audio onto it. Keyframe it **loud at the start, fading out** [7436]; peak value ≈ **4** [7474] (adjusted down when "too enthusiastic").
- **Exaggerated reaction** [7794]: duplicate the reaction clip, loudness-match the two clips (**29 vs 28**) [7836], **audio crossfade** them, fade in/out. Overall bed levels tried: **20 → 25 → 23 → 3** [7958–8160]. Boost the punchline word with Alt+click keyframe drag-up [8029].
- **Too-short SFX** [8049]: duplicate the clip, butt-join, apply a large crossfade; if the fade is still abrupt, **Right-click → New Compound Clip** [8103] then fade the single clip as one unit.

## Punch-ins (zoom + position)
- Add **zoom** keyframe in Video Effects, with **position** keyframe on the same frames [7513, 8429].
- **One frame forward** between the two keyframes so the punch is instant, not a ramp [8434].
- **Match position before/after** [7486]: cut out the pause first so the framing difference is small; a wider pre-cut makes the punch "teleport."
- **Eye-line rule** [8237]: after punching in, drag the frame horizontally until the eyes sit at the **same screen position** in both states — vertical/horizontal mismatch reads as jarring. Small Y nudge for headroom [8291].
- **Counteract camera drift/pan** [7571]: position keyframe at start, second later, nudge back to center. Same fix when the subject walks off frame [8488].
- **Consistency** [8453]: pick one punch-in zoom value and reuse it every time; inconsistency is visible. Acceptable to vary only on visibly handheld footage.

## Insert composites
- **Static screen too long** [8600]: **Generators → Solid Color → white**, shrink and place it as a panel; add the footage on a **new video track** [8649], position bottom so the on-screen subject's head-turn points at it.
- **Segment before keyframing** [8647]: cut the clip into pieces first — "easier to segment your footage when you're keyframing."
- **Reveal a graphic** [7689]: paste a white (matching background) solid-color clip over it, start the cover **slightly early** so it feels like a slideshow rather than perfectly synced, then cut to expose.
- **Picture-in-picture clip** [7731]: shrink, corner or center-align with the graphic, add **video transition → Additive Dissolve** (a fade) so the appearance isn't harsh.
- **Slide transition** [9136] when leaving primary footage for a different source (guest clip) — signals "different footage."
- **Text block** [9213]: two lines — small role line, large name — plus **Filters → Drop Shadow**; tune **Strength** up, **Drop Distance** down, **Blur** to taste [9255].
- **End fade** [9505]: drag a long fade handle at the last clip for a "cinematic fade out."

## Markers & export
- **M** places a timeline marker at the playhead to return to [8759].
- **Export** [9536]: **O/I** to set out/in points, go to **Deliver**; drag handles to adjust range; name + destination; **MP4**, timeline resolution **default**, quality **Automatic/Best**, preset **Balanced**, skip Advanced → **Add to Render Queue → Render All** [9584].

## Mistakes chapter (rules, not steps)
- **Hook = first 30s**; YouTube analytics reports the 30-second drop-off [9681].
- **Front-load editing** [9719]: 5 h/week for a 5-min video = 1 h per minute average → spend **2.5 h on the first minute**, 2.5 h on the remaining 4. He spends **hours on the first 10–15 s**. Don't confuse this with dumping memes into the first 30 s [9763].
- **Over-editing** [9776]: editing supplements the video, never stars; edit only as much as the value needs.
- **Trim every inter-take pause** [9874]: waveform dips at the last word, then rises on the next clip — that gap breaks flow. **Jump cut** = butt-join; if facial expressions look wrong, use **J/L cut**.
- **J/L cut (Premiere)** [9932]: **Alt+drag** the clip to separate audio from video; offset the edges. **L cut** = previous clip's audio carries over the incoming video; **J cut** = incoming audio starts before its video. Adjust spacing by ear [9968].
- **SFX variation** [9987]: never reuse one whoosh; alternate at least **3 variations** — repetition feels "off."
- **Music tone** [10033]: match music to the section's energy; never use upbeat music to bandage a slow section — re-record instead [10086]. Audio and visual pacing must sync.
- **B-roll relevance** [10104]: on-screen graphics/B-roll must match the spoken content.
- **Text legibility** [10137]: never let captions cover the title; ensure strong contrast against the background.

## Verified numbers/values used
Volume peak 4; mix levels 20/25/23/3; loudness match 29/28; 2.5 h + 2.5 h split; 1 h per minute baseline; 30 s hook; 10–15 s opening; 3 SFX variations; 5-min/5-h example.