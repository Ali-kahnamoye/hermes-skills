# AutoCAD 2026 — 2D draw commands: prompts, options, sysvars

Every 2D drawing command in the AutoCAD 2026 catalogue: what it creates, its options, the prompt order and the sysvars that change the result. Prompt blocks are real `accoreconsole.exe` transcripts (verified in AutoCAD 2026 core console — `out/wf1d.out.txt`, `out/wf1.out.txt`, `out/pdraw*.out.txt`, `out/dbg8.out.txt`) with `_` prefixes omitted; keywords are typed without brackets. The catalogue `console` column is blank for RECTANG, REVCLOUD, WIPEOUT, -BOUNDARY, MLSTYLE and the `MTEXT`/`-MTEXT`/`-TEXT` variants, yet RECTANG and REVCLOUD are verified working headless while -BOUNDARY and WIPEOUT fail there (details below).

## 1. Quick reference

| Command (alias) | Creates | Key options | Console |
|---|---|---|---|
| `LINE` (`L`) | one `LINE` per segment | Undo | ✔ |
| `XLINE` (`XL`) | `XLINE` (infinite) | Hor / Ver / Ang / Bisect / Offset | ✔ |
| `RAY` | `RAY` (one-ended, infinite) | none — repeats "through point" | ✔ |
| `PLINE` (`PL`) | one `LWPOLYLINE` | Arc / Halfwidth / Length / Undo / Width / Close | ✔ |
| `POLYGON` (`POL`) | closed `LWPOLYLINE` | sides, Inscribed / Circumscribed, Edge | ✔ |
| `RECTANG` (`REC` `RECTANGLE`) | closed 4-vertex `LWPOLYLINE` | Chamfer / Elevation / Fillet / Thickness / Width; Area / Dimensions / Rotation | ✔ |
| `CIRCLE` (`C`) | `CIRCLE` | 3P / 2P / Ttr, Diameter | ✔ |
| `ARC` (`A`) | `ARC` | Center, End, Angle, Direction, Radius, chord Length, Continue | ✔ |
| `ELLIPSE` (`EL`) | `ELLIPSE` (or arc) | Arc / Center, Rotation, Parameter / Included angle | ✔ |
| `DONUT` (`DO` `DOUGHNUT`) | closed 2-vertex `LWPOLYLINE` | inside / outside diameter | ✔ |
| `SPLINE` (`SPL`) | `SPLINE` | Object, Close, Fit tolerance, tangents | ✔ |
| `HELIX` | `HELIX` (spline) | Turns, turn Height, tWist, Axis endpoint, Diameter | ✔ |
| `POINT` (`PO`) | `POINT`, repeats | — | ✔ |
| `DIVIDE` (`DIV`) | `POINT`s or blocks on the object | Block | ✔ |
| `MEASURE` (`ME`) | `POINT`s or blocks on the object | Block | ✔ |
| `MLINE` (`ML`) | `MLINE` | Justification / Scale / STyle, Undo | ✔ |
| `HATCH` (`H` `BH`) / `-HATCH` (`-H`) | `HATCH` | pattern, scale, angle, internal point, Select objects | `-HATCH` ✔ |
| `GRADIENT` (`GD`) | gradient `HATCH` | via Hatch Creation tab; `-HATCH` → Gradient | not probed |
| `BOUNDARY` (`BO` `BPOLY`) / `-BOUNDARY` | `REGION` or `LWPOLYLINE` | internal point | `-BOUNDARY` inert headless |
| `REGION` (`REG`) | `REGION` | Select objects (closed loops) | ✔ |
| `WIPEOUT` | `WIPEOUT` | Frames / Polyline | prompts ✔, fails headless |
| `SOLID` (`SO`) | `SOLID` (AcDbTrace) | 3 or 4 points | ✔ |
| `3DFACE` (`3F`) | `3DFACE` | Invisible | ✔ |
| `SKETCH` | `LINE`s or `LWPOLYLINE` | Record increment | interactive only |
| `TEXT` (`DT` `DTEXT`) / `-TEXT` | `TEXT` | Justify / Style | `-TEXT` ✔ |
| `MTEXT` (`MT` `T`) / `-MTEXT` | `MTEXT` | Height / Justify / Rotation / Style / Width | `-MTEXT` ✔ |
| `REVCLOUD` | `LWPOLYLINE` (cloud) | Arc length / Object / Style | ✔ |

`3DPOLY` (`3P`), `3DMESH` and the surface/solid creators belong to the 3D reference; `TEXT`/`MTEXT` details to the annotation reference. `DONUT`, `POLYGON`, `RECTANG`, `PLINE`, `REVCLOUD` all produce lightweight polylines, so `EXPLODE` turns them into separate segments.

## 2. LINE (L)

Straight segments; each segment is a separate `LINE` object (verified: the door in `wf1` is three `LINE`s).

```
Command: LINE
Specify first point: 1000,0
Specify next point or [Undo]: 1000,200
Specify next point or [Undo]:
```

- Only `[Undo]` is offered in the 2026 prompts we captured; `U` removes the last segment, Enter ends the chain.
- Coordinates accept every form: `0,0`, `@800,0`, `@600<90`, direct distance with ORTHO/POLAR, osnap overrides (`END`, `MID`…).
- New lines take the current layer and `CECOLOR` / `CELTYPE` / `CELWEIGHT`. No command-specific sysvars.

## 3. XLINE (XL)

An infinite construction line (DXF: base point 10, unit direction 11).

```
Command: XLINE
Specify a point or [Hor/Ver/Ang/Bisect/Offset]: _H
Specify through point: 4400,3000
Specify through point:
```

| Option | Prompts (verified) |
|---|---|
| default (point) | `Specify through point:` — repeats |
| `H` Hor / `V` Ver | `Specify through point:` — repeats |
| `A` Ang | `Enter angle of xline (0) or [Reference]: 45` → `Specify through point:` — repeats |
| `O` Offset | `Specify offset distance or [Through] <Through>: 20` → `Select a line object:` — must pick a line (a point is rejected: `No usable object selected`); offset is applied to the picked line, then `Select a line object:` repeats |
| `B` Bisect | bisects an angle (vertex, start side, end side); prompts not captured |

## 4. RAY

A semi-infinite line from a start point (DXF: 10 base, 11 unit vector).

```
Command: RAY
Specify start point: 0,90
Specify through point: 50,95
Specify through point:
```

No options; it keeps asking for through points, so a script must supply the **extra Enter** at the end (verified: `(vl-cmdf "_.RAY" p1 p2 "")`).

## 5. PLINE (PL)

A single `LWPOLYLINE` with optional per-segment width and arc segments (bulge group 42; closed flag 70 = 1; verified dump).

```
Command: PLINE
Specify start point: 6000,1000
Current line-width is 0.0000
Specify next point or [Arc/Halfwidth/Length/Undo/Width]: 6900,1000
Specify next point or [Arc/Close/Halfwidth/Length/Undo/Width]: 6900,1900
Specify next point or [Arc/Close/Halfwidth/Length/Undo/Width]: _C
```

Widths:

```
Specify next point or [Arc/Halfwidth/Length/Undo/Width]: _W
Specify starting width <0.0000>: 5
Specify ending width <5.0000>: 5
```

Arc mode:

```
Specify next point or [Arc/Halfwidth/Length/Undo/Width]: _A
Specify endpoint of arc (hold Ctrl to switch direction) or
[Angle/CEnter/Direction/Halfwidth/Line/Radius/Second pt/Undo/Width]: _A
Specify included angle: 90
Specify endpoint of arc (hold Ctrl to switch direction) or [CEnter/Radius]: 100,300
Specify endpoint of arc (hold Ctrl to switch direction) or
[Angle/CEnter/CLose/Direction/Halfwidth/Line/Radius/Second pt/Undo/Width]: _L
Specify next point or [Arc/Close/Halfwidth/Length/Undo/Width]: 150,300
```

- `Close` appears only after the second point; `Length` draws the next segment to a given length in the current direction; `Halfwidth` sets width from the centreline outward; `Ctrl` in arc mode flips the arc direction.
- After `_A` (included angle) the arc prompt shrinks to `[CEnter/Radius]` — typing `_L` there fails with `2D point or option keyword required` (verified); pick the arc endpoint first, then `_L`.
- Sysvars: `PLINEWID` (0), `PLINEGEN` (0 = linetype pattern restarts per vertex; set 1 for continuous patterns), `PLINETYPE` (2 = always create optimized LWPOLYLINEs), `FILLMODE` (nonzero fills wide polylines).

## 6. POLYGON (POL)

Equilateral closed polyline, 3–1024 sides (`POLYSIDES`, default 4).

```
Command: POLYGON
Enter number of sides <4>: 6
Specify center of polygon or [Edge]: 6700,4500
Enter an option [Inscribed in circle/Circumscribed about circle] <I>: _I
Specify radius of circle: 500
```

Edge option:

```
Enter number of sides <4>: 5
Specify center of polygon or [Edge]: _E
Specify first endpoint of edge: 0,400
Specify second endpoint of edge: 50,400
```

- `I` = vertices on the circle; `C` = sides tangent to the circle. The radius prompt accepts a distance or a point; the result is a closed `LWPOLYLINE` with N vertices (verified: the `wf1` hexagon).

## 7. RECTANG (REC, RECTANGLE)

Closed `LWPOLYLINE`, 4 vertices.

```
Command: RECTANG
Specify first corner point or [Chamfer/Elevation/Fillet/Thickness/Width]: 0,0
Specify other corner point or [Area/Dimensions/Rotation]: 100,60
```

Dimensions:

```
Command: RECTANG
Specify first corner point or [Chamfer/Elevation/Fillet/Thickness/Width]: 0,500
Specify other corner point or [Area/Dimensions/Rotation]: _D
Specify length for rectangles <10.0000>: 120
Specify width for rectangles <10.0000>: 60
Specify other corner point or [Area/Dimensions/Rotation]: 120,560
```

- First-corner options: `C` Chamfer (two distances), `F` Fillet (radius), `E` Elevation (Z), `T` Thickness, `W` Width — properties stored on the polyline.
- Second-corner options: `A` Area (enter area → prompt `(Calculate rectangle dimensions based on [Length/Width]):`), `D` Dimensions (above — you must still place the rectangle with a point or Enter), `R` Rotation.
- The opposite corner may be given as `@width,height` for a relative size. The catalogue `console` flag is blank, yet RECTANG verified end-to-end in the console (`wf1`, `dbg8`, `pdraw3`).

## 8. CIRCLE (C)

```
Command: CIRCLE
Specify center point for circle or [3P/2P/Ttr (tan tan radius)]: 4000,3000
Specify radius of circle or [Diameter]: 450
```

| Option | Verified prompts |
|---|---|
| Diameter | `Specify radius of circle or [Diameter] <20.0000>: _D` → `Specify diameter of circle <40.0000>: 60` |
| `3P` | `_3P` → `Specify first point on circle:` → `Specify second point on circle:` → `Specify third point on circle:` |
| `2P` | `_2P` → `Specify first end point of circle's diameter:` → `Specify second end point of circle's diameter:` |
| `Ttr` | `Specify point on object for first tangent of circle:` → `… for second tangent of circle:` → `Specify radius of circle:` (not captured) |

DXF `CIRCLE`: centre 10, radius 40 (verified). No command sysvars; layer/colour from current settings.

## 9. ARC (A)

Several constructions; the prompt tree changes with the options chosen. All verified prompts below are from the 2026 console.

3-point (default):

```
Command: ARC
Specify start point of arc or [Center]: 0,0
Specify second point of arc or [Center/End]: 50,50
Specify end point of arc: 100,0
```

Center, start, included angle (the `wf1` door swing):

```
Command: ARC
Specify start point of arc or [Center]: _C
Specify center point of arc: 1000,0
Specify start point of arc: 1900,0
Specify end point of arc (hold Ctrl to switch direction) or [Angle/chord Length]: _A
Specify included angle (hold Ctrl to switch direction): 90
```

Start → `_C` → centre → angle is the same from the other end; `_L` instead of `_A` switches to the chord-length variant.

Start → `_E` (end) → direction or radius:

```
Specify start point of arc or [Center]: 300,0
Specify second point of arc or [Center/End]: _E
Specify end point of arc: 400,0
Specify center point of arc (hold Ctrl to switch direction) or [Angle/Direction/Radius]: _D
Specify tangent direction for the start point of arc (hold Ctrl to switch direction): 45
```
```
… _R
Specify radius of arc (hold Ctrl to switch direction): 80
```

- Default direction is counter-clockwise; `Ctrl` while answering the end/angle/direction/radius prompt switches direction.
- Enter at the first prompt continues tangentially from the last line or arc (Continue).
- DXF `ARC`: centre 10, radius 40, start angle 50, end angle 51 in radians (verified: 0.0 → 1.5708 for a 90° arc). No command sysvars.

## 10. ELLIPSE (EL)

True `ELLIPSE` entity unless `PELLIPSE` is 1 (then a polyline approximation).

```
Command: ELLIPSE
Specify axis endpoint of ellipse or [Arc/Center]: 0,250
Specify other endpoint of axis: 100,250
Specify distance to other axis or [Rotation]: 40
```
```
… : _R
Specify rotation around major axis: 30
```

Center and arc forms:

```
Command: ELLIPSE
Specify axis endpoint of ellipse or [Arc/Center]: _C
Specify center of ellipse: 2500,4300
Specify endpoint of axis: 3300,4300
Specify distance to other axis or [Rotation]: 350
```
```
Command: ELLIPSE
Specify axis endpoint of ellipse or [Arc/Center]: _A
Specify axis endpoint of elliptical arc or [Center]: 200,200
Specify other endpoint of axis: 300,200
Specify distance to other axis or [Rotation]: 40
Specify start angle or [Parameter]: 0
Specify end angle or [Parameter/Included angle]: 180
```

DXF `ELLIPSE`: centre 10, major-axis vector 11, minor/major ratio 40, start/end parameters 41/42 (verified). `PELLIPSE` (0) is the only relevant sysvar — 1 produces a polyline approximation.

## 11. DONUT (DO, DOUGHNUT)

Two concentric circles as one closed 2-vertex `LWPOLYLINE` with bulge 1.0 (verified dump).

```
Command: DONUT
Specify inside diameter of donut <1>: 150
Specify outside diameter of donut <1>: 300
Specify center of donut or <exit>: 5000,1500
Specify center of donut or <exit>:
```

- It keeps prompting `Specify center of donut or <exit>:`; Enter ends.
- `DONUTID` (0.5) and `DONUTOD` (1.0) hold the defaults. Inside diameter 0 gives a filled disc.

## 12. SPLINE (SPL)

A smooth `SPLINE` through fit points (DXF 70 = 1064; fit points 11, control points 10 — verified).

```
Command: SPLINE
Specify first point or [Object]: 1000,5000
Specify next point: 2000,5500
Specify next point or [Close/Fit tolerance] <start tangent>: 3000,4900
Specify next point or [Close/Fit tolerance] <start tangent>: 3800,5300
Specify next point or [Close/Fit tolerance] <start tangent>:
Specify start tangent:
Specify end tangent:
```

- Three Enters finish: blank point line, start tangent, end tangent (verified).
- `_F` → `Specify fit tolerance <0.0000>: 2`; `_C` closes the spline. `Object` converts a spline-fit 2D/3D polyline.
- Sysvars: `SPLFRAME` (0 hides the control frame), `SPLDEGREE` (3), `SPLKNOTS`, `SPLMETHOD`, `SPLINESEGS`/`SPLINETYPE` (for PEDIT-fit approximations).

## 13. HELIX

A 2D spiral or 3D spring, stored as a `HELIX` (spline-based) entity.

```
Command: HELIX
Number of turns = 3.0000    Twist=CCW
Specify center point of base: 0,0
Specify base radius or [Diameter] <1.0000>: 10
Specify top radius or [Diameter] <10.0000>: 5
Specify helix height or [Axis endpoint/Turns/turn Height/tWist] <1.0000>: 20
```

- Options at the height prompt: `Axis endpoint`, `Turns`, `turn Height`, `tWist`; `Diameter` is available at both radius prompts.
- The opening status line (`Number of turns = … Twist=CCW`) reports the current settings; change them with `Turns`, `tWist`, `turn Height` or `Axis endpoint` at the height prompt.

## 14. POINT (PO), DIVIDE (DIV), MEASURE (ME)

```
Command: POINT
Current point modes:  PDMODE=0  PDSIZE=0
Specify a point: 5200,4200
```

`POINT` keeps asking; Esc ends. `PDMODE` (0–99 bit-code shape) and `PDSIZE` control display — with `PDMODE 0` points are tiny dots, so set e.g. `PDMODE 3` / `PDSIZE 5` when they must be seen.

```
Command: DIVIDE
Select object to divide:
Enter the number of segments or [Block]: 4
```
```
Command: MEASURE
Select object to measure:
Specify length of segment or [Block]: 25
```

- Both place `POINT` objects (or blocks via `Block` → block name → `Align block with object? [Yes/No] <Y>:` → count/length) on the object; the object itself is unchanged.
- `DIVIDE` spaces segments evenly and starts from the first endpoint; `MEASURE` starts from the end nearest where you picked the object and steps by the given length.

## 15. MLINE (ML)

Multiple parallel lines in one `MLINE` entity (deprecated, still command-line only).

```
Command: MLINE
Current settings: Justification = Top, Scale = 20.00, Style = STANDARD
Specify start point or [Justification/Scale/STyle]: 0,800
Specify next point: 100,800
Specify next point or [Undo]:
```

- `J` → `Enter justification type [Top/Zero/Bottom] <Top>:`; `S` → `Enter mline scale <…>:`; `ST` → `Enter mline style name or [?]:`.
- Sysvars: `CMLSTYLE` (STANDARD), `CMLJUST` (0 top, 1 middle, 2 bottom), `CMLSCALE` (1.0000 in `sysvars.tsv`; the console session reported `Scale = 20.00`). `MLSTYLE` and `MLEDIT` are dialogs with no hyphen variant. For most work, `OFFSET` two parallel lines or use a polyline instead.

## 16. HATCH, -HATCH, GRADIENT

`HATCH` (`H`, `BH`; `BHATCH` is an alias) fills closed areas or selected objects and opens the Hatch Creation contextual tab. Script it with `-HATCH` (`-H`).

```
Command: -HATCH
Current hatch pattern:  ANGLE
Specify internal point or [Properties/Select objects/draW boundary/remove Boundaries/Advanced/DRaw order/Origin/ANnotative/hatch COlor/LAyer/Transparency]: _P
Enter a pattern name or [?/Solid/User defined/Gradient] <ANGLE>: ANSI31
Specify a scale for the pattern <1.0000>: 40
Specify an angle for the pattern <0>: 0
Current hatch pattern:  ANSI31
Specify internal point or [Properties/Select objects/draW boundary/remove Boundaries/Advanced/DRaw order/Origin/ANnotative/hatch COlor/LAyer/Transparency]: _S
Select objects:   1 found

Select objects:
Current hatch pattern:  ANSI31
Specify internal point or [Properties/Select objects/draW boundary/remove Boundaries/Advanced/DRaw order/Origin/ANnotative/hatch COlor/LAyer/Transparency]:
```

The verified scripted form is `-HATCH P ANSI31 40 0 S <entity> "" ""` — pattern, scale, angle, Select objects, blank to end selection, blank to end the command.

| Keyword at the main prompt | Effect |
|---|---|
| `P` Properties | asks pattern (`?` lists, `Solid`, `User defined`, `Gradient`), scale, angle |
| `S` Select objects | objects whose closed boundaries bound the hatch (`1 found` … then `Select objects:`) |
| internal point (pick) | boundary detected from the enclosing geometry, islands detected |
| `W` draW boundary | defines the boundary with draw-boundary options instead of picking an internal point |
| `B` remove Boundaries | removes islands/boundaries |
| `DR` / `O` / `AN` / `CO` / `LA` / `T` | draw order, origin, annotative, hatch colour, layer, transparency |
| `A` Advanced | island detection, gap tolerance, style, etc. |

- Sysvars: `HPNAME` (ANSI31), `HPSCALE` (1), `HPANG` (0), `HPASSOC` (1 associative), `HPBOUND` (1 polyline; 0 region), `HPGAPTOL` (0), `HPISLANDDETECTION` (1), `HPMAXAREAS` (100), `HPSPACE` (1), `HPDOUBLE` (0), `HPLAYER`/`HPCOLOR`/`HPTRANSPARENCY` ("use current"), `HPORIGIN`, `HPDRAWORDER` (3), `FILLMODE` (1).
- `GRADIENT` (`GD`) fills with a gradient; it is the Hatch Creation tab in gradient mode. There is no `-GRADIENT` in the catalogue — script a gradient with `-HATCH` and the `Gradient` pattern keyword.
- Editing/related: `HATCHEDIT` (`HE`) is dialog-only (no hyphen variant); `-HATCHEDIT` is the command-line form; `HATCHGENERATEBOUNDARY` creates a polyline from a hatch boundary; `HATCHSETBOUNDARY`, `HATCHSETORIGIN`; `HATCHTOBACK` (`HB`) sends all hatches behind everything; `SUPERHATCH` uses blocks/images as the pattern. Pattern libraries: 83 patterns in `acadiso.pat`, 72 in `acad.pat` (`data/hatch_patterns.tsv`).
- Gotchas: an open boundary gives a boundary error — close the polyline, raise `HPGAPTOL` or select closed objects with `S`; pick-point boundaries detect islands, object-selection boundaries do not; a scale that is too large shows nothing, too small floods the screen (toggle `FILLMODE` or set `HPMAXLINES`); set `HPASSOC 0` if editing the boundary must not move the hatch.

## 17. BOUNDARY, -BOUNDARY

`BOUNDARY` (`BO`, `BPOLY`) builds a closed object from an enclosed area picked at an internal point. `HPBOUND` 0 = region, 1 = polyline (default); `HPBOUNDRETAIN` keeps the boundary.

`-BOUNDARY` is catalogued as the command-line form, but in our accoreconsole probe it returned to `Command:` immediately — no internal-point prompt and no entity created (entity count unchanged) — so it is unusable headless. In the GUI use `BOUNDARY`; headless, draw the enclosing polyline yourself, use `HATCH` with `W`, or `REGION` a closed loop.

## 18. REGION (REG)

Converts closed planar loops (closed `LWPOLYLINE`, `CIRCLE`, `ELLIPSE`, closed `SPLINE`) to an `REGION` (ACIS-based; DXF `AcDbModelerGeometry` — verified).

```
Command: REGION
Select objects:   1 found

Select objects:
1 loop extracted.
1 Region created.
```

Regions are not polylines: edit them with `UNION`, `SUBTRACT`, `INTERSECT`, `MASSPROP`, `EXPLODE`/`EXPORT`. Each closed loop becomes its own region; overlapping regions combine with `UNION`/`SUBTRACT`/`INTERSECT`.

## 19. WIPEOUT

An opaque mask. The prompt builds a polygon vertex by vertex:

```
Command: WIPEOUT
Specify first point or [Frames/Polyline] <Polyline>: 600,600
Specify next point: 700,700
Specify next point or [Undo]:
```

- In the GUI, Enter after the last vertex closes the polygon and creates the wipeout; `Polyline` (the `<Polyline>` default) lets you pick an existing closed polyline instead; `Frames` toggles the frame display.
- Headless, the 2026 core console aborted right after the second point with `; error: ADS request rejected` — create wipeouts in the GUI or via AutoLISP `entmake`, not in `accoreconsole` scripts (verified).
- Sysvars: `WIPEOUTFRAME` (1; 0 = frame not plotted/displayed), `TFRAMES`; `DRAWORDER` to move the wipeout behind linework. A wipeout hides rather than erases — select it and `ERASE` to remove.

## 20. SOLID (SO)

2D filled triangle or quadrilateral (`SOLID` on disk is an `AcDbTrace` with corners 10–13 — verified).

```
Command: SOLID
Specify first point: 0,0
Specify second point: 20,0
Specify third point: 0,20
Specify fourth point or <exit>: 20,20
Specify third point:
```

- Answer the third point with Enter for a triangle.
- For a quadrilateral give the corners in **Z order** — lower-left, lower-right, upper-left, upper-right — i.e. the 3rd and 4th perimeter corners are swapped (1, 2, 4, 3). Entering them around the perimeter bow-ties the quad. AutoCAD stores the typed order unchanged in DXF 10–13 (verified: `10=(0,0) 11=(20,0) 12=(0,20) 13=(20,20)`), and the trace is drawn 10→11→13→12.
- After the fourth point the command asks for another `third point` to chain solids; Enter ends.
- `FILLMODE 0` shows only outlines. SOLID is not a 3D solid — use `BOX`/`EXTRUDE` for those.

## 21. 3DFACE (3F)

Three- or four-sided surface face in 3D; one `3DFACE` entity per face.

```
Command: 3DFACE
Specify first point or [Invisible]: 50,0
Specify second point or [Invisible]: 70,0
Specify third point or [Invisible] <exit>: 70,20
Specify fourth point or [Invisible] <create three-sided face>: 50,20
Specify third point or [Invisible] <exit>:
```

- `I` (Invisible) before a point hides the edge that starts there (`70` flags).
- Third point Enter → triangular face. After the fourth point it prompts for the next third point so adjacent faces can share an edge; Enter ends.

## 22. SKETCH

Freehand recording: lines by default, or a polyline when `SKPOLY 1`.

- In `accoreconsole` the sequence `Record increment <1.0000>:` then `Specify second point:` stalled until the run timed out (verified) — `SKETCH` is interactive-only; do not put it in scripts. Use `SPLINE` or `PLINE` arcs instead.
- Sysvars: `SKETCHINC` (record increment, 0.1), `SKPOLY` (0 lines), `SKTOLERANCE`. Catalogue category: Surface - Curves ("Draws a freehand spline").

## 23. TEXT / MTEXT (pointers)

Single-line text: `TEXT` (`DT`, `DTEXT`) or scripted `-TEXT`:

```
Command: -TEXT
Current text style:  "Standard"  Text height:  3  Annotative:  No  Justify:  Left
Specify start point of text or [Justify/Style]: 1000,2600
Specify height <3>: 250
Specify rotation angle of text <0>: 0
Enter text: LIVING ROOM 24 m2
```

Multiline text: `MTEXT` (`MT`, `T`) opens the in-place editor; `-MTEXT` stays on the command line:

```
Command: -MTEXT
Current text style:  "Standard"  Text height:  250  Annotative:  No
Specify first corner: 4500,2000
Specify opposite corner or [Height/Justify/Line spacing/Rotation/Style/Width/Columns]: 7000,2700
MText: KITCHEN + DINING
MText:
```

- `-MTEXT` reads text until a blank line; `\P` inside the string starts a new paragraph (`LINE1\PLINE2` — verified in the DXF dump).
- Sysvars: `TEXTSIZE` (0.2 in acadiso.dwt), `TEXTSTYLE` (Standard), `TEXTEVAL` (0), `MTEXTED` (Internal), `TEXTFILL`. Dimension styles, leaders, tables: see the annotation reference.

## 24. REVCLOUD

A revision cloud; the result is a closed `LWPOLYLINE` of arc segments (verified: entity type `LWPOLYLINE` in `wf1`).

```
Command: REVCLOUD
Minimum arc length: 0.5   Maximum arc length: 0.5   Style: Normal   Type: Freehand
Specify start point or [Arc length/Object/Style] <Object>: _A
Specify minimum length of arc <0.5>: 40
Specify maximum length of arc <40>: 40
Specify start point or [Arc length/Object/Style] <Object>: _O
Select object:
Reverse direction [Yes/No] <No>:
Revision cloud finished.
```

- The verified scripted form is `(vl-cmdf "_.REVCLOUD" "_A" "40" "40" "_O" <entity> "")`; the final `""` accepts `Reverse direction <No>` — omit it and REVCLOUD waits (verified).
- `_A` sets the min/max arc length; `_O` converts an existing closed object (polyline, circle, rectangle); `_S` selects Style (`Normal`/`Calligraphy`); a picked start point draws a freehand cloud.
- `_R` (Rectangular) is not part of this prompt tree — typing it gave `Point or option keyword required` (verified).
- Sysvars: `REVCLOUDARCVARIANCE`, `REVCLOUDCREATEMODE`, `REVCLOUDGRIPS`; the catalogue notes that 2020+ adds `REVCLOUDLAYER` and `REVCLOUDSCALEMODE`. Choose arc lengths relative to plot scale (e.g. 40 for a 1:100 A1 sheet); the cloud is drawn on the current layer (in `wf1`, `A-DIMS`).
