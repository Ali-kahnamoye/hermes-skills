---
name: solidtorial-24-lessons
description: Drill AutoCAD drafting standards from 24 Solidtorial lessons
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [windows, linux, macos]
metadata:
  hermes:
    tags: [autocad, drafting, standards, exercises]
---

# Solidtorial 24 lessons - AutoCAD 2D bootcamp

## When to Use

Use when drilling or teaching AutoCAD 2D drafting standards (projection, dimensioning, sections, threads, surface finish, title blocks) with real graded exercises, or when a printed exercise sheet needs its stated dimensions/rules looked up.

Reference for practising the Solidtorial AutoCAD 2D/3D bootcamp: 24 numbered lessons, each with a part, metric (ISO first angle, A3) and inch (ASME third angle, ANSI B) sheets, practice part and solution files (20 download files per lesson: dwg, dxf, pdf, step, stl).

## Files

- `references/lessons-digest.md` - the digest: quick table of the 24 lessons, cross-lesson standards, then per lesson: what it teaches, numeric data (model sizes, practice variant, inch sizes, key values), commands with aliases, rules/checks.
- The digest also covers the site's `commands.html` cheat sheet in an appendix (not one of the 24 lessons).
- All 480 exercise files (52 MB) live on this host at `E:/AutoCAD 2026/_learning/solidtorial/` (folders `01-coordinates` .. `24-exploded-view-drawing`, plus `catalog.json/.md`, `manifest.json` with sha256, `NOTES.md`).
- Verified rebuilds of two lessons (drills, headless accoreconsole): `E:/AutoCAD 2026/_learning/drills/` (drill01 = lesson 1, drill02 = lesson 3; see drills/README.md).

## The 24 lessons

| # | slug | Practice part | Core skill |
|---|------|---------------|-----------|
| 1 | coordinates | stepped plate | `#X,Y`, `@X,Y`, `@len<angle`; ID/DIST checks |
| 2 | object-snap | two-boss link | running snaps, TAN, osnap tracking |
| 3 | offset | flat gasket | OFFSET band, TRIM center lines |
| 4 | fillet | angle bracket | FILLET R / radius 0, CHAMFER |
| 5 | polar-array | hub flange | ARRAYPOLAR, bolt circle |
| 6 | linetypes | shaft support | layers per line type, LTSCALE |
| 7 | orthographic-drawing | stepped block | XLINE projection + 45 deg miter |
| 8 | dimensioning | V-block | DIMSTYLE values, DIMLINEAR/ANGULAR |
| 9 | sectional-view | V-belt pulley | full section, ANSI31 hatch |
| 10 | isometric-drawing | inclined block | ISODRAFT, isoplanes, isocircle |
| 11 | title-block | base plate on A3 | layout, border, title block, locked viewport, DWT |
| 12 | engineering-drawing | ribbed bearing bracket | full sheet from blank to PDF |
| 13 | polyline | bell crank | PEDIT/JOIN, closed polyline, area, keyway |
| 14 | blocks | mounting rail | BLOCK/INSERT/BEDIT/WBLOCK |
| 15 | first-angle-projection | T-slot guide block | first angle placement + symbol |
| 16 | third-angle-projection | clevis bracket | third angle placement + symbol |
| 17 | auxiliary-view | 45 deg plate bracket | rotate UCS, partial auxiliary view |
| 18 | half-section-view | flanged cover | half section, diameters from the axis |
| 19 | thread-drawing | M16 stud | ISO 6410 thread convention, M callout |
| 20 | surface-finish-symbols | dovetail slide | Ra symbol block + attribute, H7 fit |
| 21 | oblique-drawing | bearing block | cabinet oblique, ellipses |
| 22 | 3d-modeling | vise jaw | BOX/EXTRUDE/UNION/SUBTRACT, MASSPROP |
| 23 | 3d-to-2d | ribbed base | VIEWSTD, VIEWBASE, FLATSHOT |
| 24 | exploded-view-drawing | pulley assembly | separate solids, 3DMOVE, balloons, parts list |

## How to use for practice

1. Open `references/lessons-digest.md`, find the lesson in the table and read its **What it teaches** + **Rules/checks** before drawing.
2. Set up the sheet the way the lesson states: metric from `acadiso.dwt` (ISO first angle, A3) or the inch sheet (ASME third angle, ANSI B). Draw at 1:1 in model space; the sheet scale (1:1 or 1:2, stated in the lesson's Data) belongs to the viewport.
3. Draw the exercise part from **Data**, then dimension it and run the checks in **Rules/checks** against your drawing. The site's own checklist is repeated in lesson 12.
4. Redraw the **Practice** variant listed in Data (it has different sizes, no steps shown), then compare with the solution sheet or files.
5. Drill the commands from the **Commands** line: type the alias, not the menu. A dot means no default alias - type the full name.
6. When a rule is violated (hidden line thick, dimension on a hidden edge, top view on the wrong side, unhatched rib, 2/3 circle root, Ra bar missing), quote the matching bullet back and fix it.

## Non-negotiables the pages repeat

- One layer per line type: visible 0.50 mm, hidden 0.25, center 0.18, dimensions 0.18; everything ByLayer.
- Each size dimensioned once, in the view where it is visible; `<>` keeps the measured value.
- First angle: top below, left view on the right; third angle: top above, right view on the right; the truncated-cone symbol goes in the title block.
- Part at 1:1 in model space, title block and border in the layout, viewport locked.
- Sections hatch only cut material, same ANSI31 angle for the whole part, no hidden lines behind the cut.
- Threads: thick crest, thin root, 3/4 root circle, callout replaces the diameter sign.
- Ra in micrometres (ISO) or microinches (ASME); bar = machining required.
- Lessons 22-24 need full AutoCAD (not LT).

Nothing in the digest comes from outside those 24 pages and the command index; if a size or rule is missing there, report it as not stated on the site rather than inventing it.
