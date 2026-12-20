---
name: premium-slide-design
description: "Premium decks: cinematic slides, timelines, morph motion"
version: 1.0.0
author: Hermes (learned from user clips)
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [slides, powerpoint, pptx, deck, presentation, design, timeline, morph, academic, pitch]
    category: creative
    related_skills: [microsoft-office, persian-seminar-deck, popular-web-designs]
---

# Premium Slide Design

Design system for decks that look "designed" rather than "generated": full-bleed
imagery, gradient scrims, curved timelines, thin typography, one accent, Morph
motion. Mechanics (creating the .pptx) live in `microsoft-office`; this skill is
the look, the layout rules, and the recipes.

## When to Use

- "make my slides look professional / premium / modern", pitch deck, academic
  presentation, webinar, product launch deck.
- A user shows a reference reel/screenshot and wants that look reproduced.
- Persian academic decks: use that template's layout, but apply the type,
  contrast and motion rules here (`persian-seminar-deck` owns RTL specifics).

## Core Rules (apply to every slide)

1. **One full-bleed image, never a tiled pattern.** Images bleed to all four
   edges; text sits on a *gradient scrim*, never on a flat solid box.
2. **Contrast is engineered, not hoped for.** White text only where the scrim
   is at least 70% opaque under the glyphs. Squint at the slide: if photo
   texture shows through the letters, the scrim is too weak.
3. **Type:** one family (Inter, Helvetica Now, Segoe UI, or the brand font),
   two weights. Titles 44-60 pt, body 18-22 pt, captions 12-14 pt, hero
   numerals 120-200 pt *light* weight.
4. **Hierarchy by size and weight, not by color.** Title semibold, body light,
   one accent.
5. **Exactly one accent color, at most 5% of pixels** (a folder icon, a
   highlight dot, one active tab). A second accent reads as "template".
6. **Negative space at least 30%.** If a slide needs more content, split it.
7. **One idea per slide:** 12 words max in the title, 3 bullets max, 12 words
   each max.
8. **Grid:** 12 columns, 0.42" (about 60 px at 1440 wide) margins on
   13.33"x7.5"; every element snaps to a column edge.
9. **Colors come out of the photo** (sample two tones), not from a PowerPoint
   theme palette. Ground: warm off-white `#F2F1EE` or near-black `#0B0C0E`.
10. **One motion grammar for the whole deck.** Morph transition everywhere;
    each slide differs from the previous by exactly one element's position or
    size. That continuity is what sells "premium".

## Recipes

### R1 - Photo background + gradient panel (the workhorse slide)

The most reused move in the clips: the image fills the slide, a rectangle with
a black-to-transparent gradient guarantees legibility on the text side.

1. Insert the background image, crop to fill the slide (Picture Format ->
   Crop -> Fill), no border.
2. Insert a rectangle over the text zone (typically the left 45% or the bottom
   40%), no outline.
3. Format Shape -> Fill -> **Gradient fill**, Type Linear, Angle 90 degrees (or
   0 for a left panel). Stop 1: black, opacity 100% at position 0%. Stop 2:
   black, opacity 0% at position 100%. Set the angle so the *opaque* edge is
   the slide edge and the *transparent* edge fades into the photo.
4. Shape Outline -> **No Outline**.
5. Text on the panel: white. Secondary lines about 90% white, not gray.

Verified step order from the tutorial clip: "Insert a background image. Add a
rectangle shape. Right-click and format the shape. Set the fill to a black
gradient. Remove the outline."

### R2 - Curved timeline (series of slides, animated with Morph)

1. Insert -> Shapes -> Arc/Curve; drag so the arc sweeps bottom-left to
   upper-right. Line white, 2 pt, round cap, no fill.
2. **Node dots:** oval, No Fill, white outline 2 pt, about 0.22", one per
   period, sitting *on* the arc.
3. **Active marker:** a second oval, white fill, no outline, about 0.5", on the
   current period; optional white Glow (10 pt) so it reads as a halo.
4. Year labels 12-14 pt white; the current year 36-44 pt semibold.
5. Content block on the opposite side: 44 pt title, 3 white bullets, 18 pt.
6. Duplicate the slide per stage (Ctrl+D keeps object names, which Morph needs),
   move the active marker one node, enlarge that year, swap the background
   image, rewrite the block.
7. Select all slides -> Transitions -> **Morph**. In Effect Options choose
   "Objects" so unmatched shapes fade instead of jumping.

Verified from the clip: "Add a circle shape. Set no fill. White outline, two
point width. Add another circle. Set the fill to white. Remove the outline.
Hold Control and drag to duplicate. Add your content. Duplicate the slide.
Change the background image. Update the years in the timeline. Change the
content. Duplicate and repeat for each stage. Select all slides and apply morph
transition."

### R3 - Modern pitch-deck showcase (warm light template)

- **Cover:** off-white ground, two abstract rounded shapes half off-canvas (one
  dark gray, one muted mint), 2-line title centered, company name 14 pt
  letterspaced at the bottom.
- **Product slide:** giant light numeral "02" (about 160 pt) top-left, claim or
  price beside it, three 14 pt lines bottom-left, image right inside a rounded
  rectangle - plus an **offset duplicate outline** behind it (second rounded
  rect, about 6 px offset, 1 px stroke, no fill). That double frame is the whole
  "expensive" cue.
- **Feature grid:** 2x2 rounded cards (radius about 24 px), white cards on the
  warm ground, 12 pt label + 18 pt body, identical icon top-left of each.
- **Closing:** "Any Questions?" alone, centered, 60 pt light. Nothing else.

### R4 - Academic / university deck

- **Title:** deep navy ground (#0E1A33), crest at left inside a thin circle
  frame, 3-line all-caps title 28 pt with wide tracking, institution name 10 pt
  letterspaced under it, thin white rounded-rect frame at the right as a photo
  placeholder.
- **Body slides:** right sidebar (about 28% width) = agenda, 14 pt; the active
  item is a filled tab, the rest at 50% opacity. Content zone = three numbered
  blocks: "01/02/03" at 40 pt light + 16 pt body copy.
- **Identity strip:** presenter + role, bottom right, 11 pt.
- **Accent:** one warm color (amber) used only on the active tab.

### R5 - Cinematic dark deck, 18 slides (the AI-generated look)

Narrative skeleton that reads as premium regardless of topic: title -> "why
here" context (text left / landscape right) -> arc timeline -> one chart ->
three hero stats (26 / 1214 / 857) -> full-bleed panorama -> repeat chapter.
Rules: all photos are the same subject with the same saturation and grain; one
accent; every slide numbered "n/N" bottom-left; no bullet exceeds one line.

## Implementation Notes

- **Creating the file:** `microsoft-office` (its PowerPoint reference and
  `pptx_create.py`).
- **Gradient in python-pptx:** `shape.fill.gradient()`, then
  `fill.gradient_stops[0]` and `[1]`; set `.position` and `.color.rgb`.
  Transparency is not exposed - write it in XML (`<a:alpha val="0"/>` inside
  the stop's color element).
- **Morph in python-pptx:** no API. Append
  `<p:transition><p159:morph option="byObject"/></p:transition>` to
  `slide._element` with the `p159` namespace
  `http://schemas.microsoft.com/office/powerpoint/2015/09/main`. Morph pairs
  shapes by name, so keep names identical across duplicated slides. Verify in
  PowerPoint before shipping.
- **HTML deck instead of PPTX:** same rules; scrim is
  `linear-gradient(90deg, #000 0%, transparent 100%)`, curved timeline is an SVG
  path revealed with `stroke-dasharray`, Morph becomes CSS transitions on
  `transform` with shared element ids.
- **Persian/RTL decks:** layout rules apply unchanged; typography, fonts and
  bidi stay per `persian-seminar-deck`.

## Reference Frames

`assets/` holds the frames these recipes were derived from: `timeline_wip.jpg`
(gradient panel mid-build), `timeline_done.jpg` (curved arc + active-year
halo), `pitch_product.jpg` (offset double frame, giant numeral), `grid_num.jpg`
(numbered section grid), `academic_title.jpg`, `academic_problem.jpg` (sidebar
agenda + 01/02/03), `cinematic.jpg`.

## Pitfalls

- Text on a photo with no scrim: fine on a laptop, invisible on a projector.
  Always build R1's panel under text.
- Subject's face or eyes under a text block - move the crop, never the text.
- Two accents, or stock theme colors, instantly reads "AI-generated".
- Morph silently ignores objects whose names differ between slides; pasting a
  shape renames it. Duplicate slides, then edit in place.
- Bullets longer than 12 words turn a slide into a document - split it.
- Flat white ground with black text is not minimal, it is unfinished: tint the
  ground and add one off-canvas shape.

## Template libraries

`references/open-design-deck-templates.md` — catalog of the 58+ HTML deck starters in
`nexu-io/open-design` (`design-templates/`): which look maps to which room (editorial,
brutalist, pitch, academic, dark-technical), the clone/copy command, and which to avoid on a
projector. Use it to pick a *visual system*, then build with this skill's rules.

## Source Clips

`references/source-clips.md` - per-clip notes: what each ingested reel showed,
verbatim transcript, and the rule it produced. `references/ingest-log.md` - the
running log the folder watcher appends to.
