# Solidtorial 24 lessons - digest

Source: 24 saved lesson pages of the Solidtorial AutoCAD 2D bootcamp (slugs in the table below), read from their visible article text only (navigation, footer and "Updated" dates dropped). Every number, size and rule below is quoted or paraphrased from those pages; nothing has been added from outside them. Every lesson comes with a metric sheet (ISO first angle on A3) and an inch sheet (ASME third angle on ANSI B; the inch sheet of lesson 15 is also first angle), each for the exercise, the practice part and the solution; sheet scale is 1:1 or 1:2 and is noted in a lesson's Data only where the steps depend on it.

**Files:** every lesson offers 20 downloadable files; the five extensions are dwg, dxf, pdf, step and stl. No lesson lists a different count. Commands are written `COMMAND(ALIAS)`; `·` means no default alias.

## Quick table

| # | slug | Topic | Files |
|---|------|-------|-------|
| 1 | coordinates | Coordinates, stepped plate | 20: dwg/dxf/pdf/step/stl |
| 2 | object-snap | Osnaps, two-boss link | 20: dwg/dxf/pdf/step/stl |
| 3 | offset | Offset + TRIM, flat gasket | 20: dwg/dxf/pdf/step/stl |
| 4 | fillet | Fillet/chamfer, angle bracket | 20: dwg/dxf/pdf/step/stl |
| 5 | polar-array | Polar array, hub flange | 20: dwg/dxf/pdf/step/stl |
| 6 | linetypes | Layers + linetypes | 20: dwg/dxf/pdf/step/stl |
| 7 | orthographic-drawing | Three projected views | 20: dwg/dxf/pdf/step/stl |
| 8 | dimensioning | Dimensioning style, V-block | 20: dwg/dxf/pdf/step/stl |
| 9 | sectional-view | Full section, pulley | 20: dwg/dxf/pdf/step/stl |
| 10 | isometric-drawing | Isometric, inclined block | 20: dwg/dxf/pdf/step/stl |
| 11 | title-block | A3 layout + title block | 20: dwg/dxf/pdf/step/stl |
| 12 | engineering-drawing | Final 2D project, bracket | 20: dwg/dxf/pdf/step/stl |
| 13 | polyline | Polyline, bell crank | 20: dwg/dxf/pdf/step/stl |
| 14 | blocks | Blocks, mounting rail | 20: dwg/dxf/pdf/step/stl |
| 15 | first-angle-projection | First angle + symbol | 20: dwg/dxf/pdf/step/stl |
| 16 | third-angle-projection | Third angle + symbol | 20: dwg/dxf/pdf/step/stl |
| 17 | auxiliary-view | Auxiliary view, 45° plate | 20: dwg/dxf/pdf/step/stl |
| 18 | half-section-view | Half section, flanged cover | 20: dwg/dxf/pdf/step/stl |
| 19 | thread-drawing | Screw threads, M16 stud | 20: dwg/dxf/pdf/step/stl |
| 20 | surface-finish-symbols | Surface finish Ra | 20: dwg/dxf/pdf/step/stl |
| 21 | oblique-drawing | Cabinet oblique | 20: dwg/dxf/pdf/step/stl |
| 22 | 3d-modeling | 3D solids, vise jaw | 20: dwg/dxf/pdf/step/stl |
| 23 | 3d-to-2d | VIEWBASE / FLATSHOT | 20: dwg/dxf/pdf/step/stl |
| 24 | exploded-view-drawing | Exploded assembly | 20: dwg/dxf/pdf/step/stl |

## Cross-lesson standards the pages repeat

- **Projection:** first angle = view placed opposite to where it is seen from (top below, left on the right); third angle = view placed on the side it is seen from (top above, right on the right); the truncated-cone symbol goes in the title block, circles right of the cone for first angle, left for third (15, 16).
- **Sheet and model:** draw the part full size (1:1) in model space; the scale belongs to the viewport; build border and title block in a layout at paper size; lock the viewport and keep its frame on a non-plotting layer (11, 12).
- **Title block must match the sheet:** title, drawing number, scale, units, material, projection (ISO 7200 lists the fields, ASME Y14.1 the sheet sizes) (11, 12).
- **One layer per line type:** visible continuous thick 0.50 mm, hidden dashed 0.25 mm, center 0.18 mm, dimensions 0.18 mm; thick:thin about 2:1; color, linetype and lineweight ByLayer (6).
- **Dimensions:** each size once, in the view where the edge is visible, never on a hidden line; overall sizes outermost; `<>` keeps the measured value, `%%c` diameter, `%%d` degree sign; text height set for the printed size, overall scale for 1:2 (8, 12).
- **Sections:** hatch only cut material (ANSI31, same angle for all cut areas of one part); no hidden lines behind the cut; a half section suits symmetric parts and keeps the center line as the only boundary (9, 18).
- **Threads:** ISO 6410 convention - thick crest, thin root, 3/4 root circle in the end view, chamfer circle omitted, callout replaces the diameter sign (`M16`) (19).
- **Surface finish:** Ra in micrometres on ISO drawings, microinches on ASME (1.6 um = 63 uin); bar = material must be removed, circle in the V = must not be removed; ISO 1302 (replaced 2021 by ISO 21920-1) / ASME Y14.36 (20).
- **No 2D automatic command exists for** threads, surface finish symbols, auxiliary views or oblique drawings - each is built by hand with the steps given (17, 19, 20, 21).
- **Blocks and arrays:** an associative array is edited as one object (5); a block is changed through its definition with BEDIT, never by exploding a copy (14).
- **3D:** lessons 22-24 need the full version of AutoCAD (LT cannot create solids); the 3D models and STEP/STL files carry smooth cylinders, not helical threads (19, 22, 23, 24).


## Lesson digests

### 1. coordinates — Coordinate input on a stepped plate
**What it teaches:** Build a 2D outline entirely from typed coordinates (absolute `#X,Y`, relative `@X,Y`, polar `@len<angle`), then verify with ID/DIST.
**Data:** Plate 6 thick; 100 wide at bottom, 60 high left, step drops to 30 over last 40 mm; 20 x 20 chamfer top-left (diagonal 28.2843 at 225°). Steps: @100,0 → @0,30 → @-40,0 → @0,30 → @-40,0 → @-20,-20, close with C. Edge view 100 x 6. Practice variant: 120 wide, 70 high, step to 35 over last 50, 25 x 25 chamfer, 8 thick. IDs: top of step = X60, Y60; chamfer = 28.28 at 225°.
**Commands:** UNITS(UN) decimal/0.00/mm; LINE(L) outline from coordinates; RECTANG(REC) 100 x 6 edge view; DIST(DI) check chamfer; DIMLINEAR(·) dimension.
**Rules/checks:**
- Start at 0,0 so corners equal part sizes; comma is the XY separator, decimal point is a dot (`28.2843`)
- angles counter-clockwise from +X (90° up, 270° down); with Dynamic Input on, use `#` for absolute and `@` for relative (later points default relative)
- first point typed without `#` is still absolute; F12 toggles Dynamic Input, F3 osnap, F8 Ortho
- with Ortho/polar tracking on you may type length only (direct distance entry); check with ID + endpoint snap, DIST for length/angle
- 2D lessons stay in World UCS.

### 2. object-snap — Running snaps and tangent lines on a two-boss link
**What it teaches:** Choose a small set of running object snaps, draw tangent sides between circles, and place a second center by object snap tracking.
**Data:** Link 10 thick; bosses R30 and R18 with centers 90 apart; holes Ø30 and Ø16; sides tangent to both bosses; edge view 10 high with hidden hole lines. Practice: R35/R20, centers 110, holes Ø36/Ø18, 12 thick. Inch: R1.250 and R.750, centers 3.500 apart.
**Commands:** OSNAP(OS) pick Endpoint/Center/Quadrant/Intersection; CIRCLE(C) bosses by radius, holes by Diameter option; LINE(L) sides with TAN; TRIM(TR) inner arcs; DIMRADIUS(DRA) R30/R18; DIMDIAMETER(DDI) Ø30/Ø16; DCE (DIMCENTER) center mark.
**Rules/checks:**
- Running snaps apply to every point; overrides typed at a prompt (END, MID, CEN, QUA, INT, TAN) apply to the next point only and override running snaps
- keep 3–4 running (Endpoint, Center, Quadrant, Intersection) and leave Tangent off as a running snap — call it with `TAN` when needed; F3 toggles osnaps, F11 tracking
- Tab cycles candidate snaps; acquire a tracking point by hovering (not clicking), then type the distance
- circles sharing a center: snap depends on which circle you click; dimension centers with the Center snap.

### 3. offset — Constant-width band with OFFSET and TRIM
**What it teaches:** Offset a closed polyline to make a band of constant width, use offsets of center lines for hole positions, trim center lines back.
**Data:** Gasket 3 thick; outline 120 x 80 with R15 corners; window leaves a 12 band all round (offsets to 96 x 56, corners R15−12 = R3); 4x Ø8 holes on the band, 60 apart along the long sides, 30 from each end, 6 from the edge (rows at y = 6 and y = 74; columns at x = 30 and x = 90); edge view 120 x 3. Practice: 140 x 90, R18 corners, 14 band, 4x Ø9, 35 from ends, 70 apart, 3 thick, window corners R4. Inch: 4.500 x 3.000, R.500, .375 band, 4x Ø.250.
**Commands:** RECTANG(REC) 120 x 80 with Fillet option R15; OFFSET(O); LINE(L) center lines; CIRCLE(C) 4x Ø8; TRIM(TR) center lines.
**Rules/checks:**
- Offset reduces an arc radius inward by the offset distance (R15 − 12 = R3; outward R27) — keep the band narrower than the corner radius; offset a single polyline, not separate lines, or corners gap
- click the side the copy goes to; OFFSET puts the copy on the original's layer (draw the first center line on CENTER)
- TRIM clicks the piece to remove (Quick mode trims to nearest object), Shift-click switches TRIM/EXTEND; OFFSET options Through, Erase, Layer, Multiple
- blocks, text and dimensions cannot be offset.

### 4. fillet — Rounded and sharp corners on a drilled angle bracket
**What it teaches:** FILLET with a radius for outside/inside arcs, radius 0 to join lines sharp, and when CHAMFER is the right tool.
**Data:** Base 80 x 50 x 10 with two Ø10 holes and R10 front corners; wall 10 thick, 60 high, Ø12 hole 40 above the bottom; R5 inside fillet; holes 20 from the front edge, first 20 from the left end, second 40 further. Practice: base 100 x 60 x 12, R12 corners, 2x Ø12 holes 25 from front and ends, wall 12 thick, 70 high, Ø14 hole 45 above bottom, R6 inside fillet. Inch: R.375 outside, R.190 inside.
**Commands:** LINE(L); FILLET(F) with R and Polyline options; CIRCLE(C); DIMRADIUS(DRA); CHAMFER(CHA) Distance option.
**Rules/checks:**
- FILLET keeps the last radius and a new drawing starts at radius 0 → set R first; pick the parts of the lines to keep
- radius must fit between the two lines; two parallel lines fillet to a half circle regardless of radius
- Trim mode must be on; Shift-pick applies radius 0 once without changing the stored radius
- fillet a whole polyline with the Polyline option; outside radius removes material (convex), inside radius adds it
- fillets dimensioned as radius (`R10`, never diameter), equal ones as `2x R10` or a note "Unspecified fillets R2"; chamfer = straight cut, given as two distances or distance+angle, dimensioned `10 x 45°`
- radius 0 in either command yields a sharp corner.

### 5. polar-array — Bolt holes around a hub flange
**What it teaches:** Place a first item at an angle with FROM + polar coordinates, repeat it with ARRAYPOLAR, and edit the associative array afterwards.
**Data:** Sheet scale 1:2. Disc Ø100 x 12; hub Ø50 rising 30 (42 overall); Ø25 through bore; 2 x 45° chamfer on hub top (appears as Ø46 circle from above); 4x Ø10 on a Ø76 bolt circle at 45°/135°/225°/315° (first hole at @38<45 from the center); holes project 26.87 each side of the axis (38 x cos 45°). Practice: Ø120 x 14 disc, Ø60 hub 35 high, Ø30 bore, 2 x 45° chamfer, six Ø11 on Ø92, first hole at the top. Inch: Ø4.000, 4x Ø.375 on Ø3.000, Ø2.000 hub, Ø1.000 bore.
**Commands:** CIRCLE(C); FROM at the center prompt; ARRAYPOLAR (Items I, fill angle 360); ARRAY(AR) asks type polar/rectangular/path; CHAMFER(CHA); DIMDIAMETER(DDI); EXPLODE(X).
**Rules/checks:**
- Fill angle 360 for a full ring (4 items → 90° apart); pick the true flange center (Center snap) or holes leave the bolt circle
- the array is associative — one object, grips/ribbon edit item count and angle, Ctrl-click edits one item, EXPLODE only when the count is final; "Rotate items" turns text/blocks with each copy
- dimension a bolt circle once by diameter plus `4x Ø10` and equal spacing is assumed — do not dimension each hole position; bolt circle drawn on the CENTER layer as a center line
- diameter values on linear dims use the `%%c` prefix.

### 6. linetypes — Layers, line types and lineweights on a shaft support
**What it teaches:** Build the drawing's layers (color, linetype, lineweight), load HIDDEN/CENTER linetypes, fix dash scale with LTSCALE, keep everything ByLayer.
**Data:** Base 100 x 40 x 12; two slots 18 long x 11 wide (R5.5 ends), centers 14 from the ends, 72 apart; upright 50 wide x 30 deep, R25 around a Ø30 bore whose axis is 50 above the bottom; R3 fillets. Practice: base 120 x 50 x 14, slots 22 x 13, centers 16 from ends, upright 60 wide x 36 deep, R30, Ø36 bore 60 above bottom, R4 fillets. Inch base 4.000 x 2.000 x .500. Solution-file layers: VISIBLE white Continuous 0.50 mm; HIDDEN gray HIDDEN 0.25; CENTER red CENTER 0.18; DIMENSIONS blue Continuous 0.18.
**Commands:** LAYER(LA); LINETYPE(LT) Load HIDDEN/CENTER; LTSCALE(LTS); LWEIGHT(LW); MATCHPROP(MA).
**Rules/checks:**
- One layer per line type — visible continuous thick, hidden dashed thin, center long-dash/short-dash thin, dimension continuous thin; thick:thin about 2:1 (ISO proportion)
- keep color, linetype and lineweight ByLayer — an object's own color overrides its layer; a new drawing has only Continuous, so load HIDDEN/CENTER from acadiso.lin (mm-sized dashes in a metric drawing from acadiso.dwt)
- LTSCALE 1 for 1:1 sheets, 2 for 1:2 sheets — larger value = longer dashes; CELTSCALE scales new objects only (× LTSCALE)
- PSLTSCALE for layout viewports (not needed in model space); turn on Show/Hide Lineweight to see weights on screen
- use MA to move a line to the right layer; .lin files define patterns (e.g. `*DASH6,Dashed 6 mm` / `A,6,-3` = 6 mm dash, 3 mm gap).

### 7. orthographic-drawing — Three aligned views of a stepped block
**What it teaches:** Choose the front view, project top and side views with XLINE, carry depths through a 45° miter line, decide visible vs hidden per view.
**Data:** Block 90 long x 50 deep; left part 20 high with a slot 20 wide x 10 deep starting 15 from the left end; right part 40 long rises to 45, counterbored hole Ø14 through, counterbore Ø24 x 6, 5 x 45° chamfer on its top front edge. Practice: 100 long, 60 deep, 22 high left, slot 24 wide x 12 deep from 18, right part 45 long to 50 high, hole Ø16 / counterbore Ø28 x 7, 6 x 45° chamfer. Inch footprint 3.500 x 2.000, third angle. Sheet: first angle (ISO).
**Commands:** LINE(L); XLINE(XL) Ver/Hor/45°; OFFSET(O); TRIM(TR); CIRCLE(C); LAYER(LA); MOVE(M) with Ortho.
**Rules/checks:**
- Front view = most characteristic shape with fewest hidden lines; first angle: top view BELOW the front view, left view on the RIGHT
- third angle: top above, right view on the right; project, never re-measure — 45° miter line turns top-view depths 90° into the side view
- each view gives two of three sizes (front = length+heights, top = length+depth, side = depth+heights); a hidden edge still needs hidden lines unless another view shows it clearly
- construction lines on their own CONSTRUCTION layer, frozen/deleted at the end; move a view with Ortho on so it slides along its projection line
- a flat plate needs one view plus a thickness note.

### 8. dimensioning — Dimension a V-block with a real style
**What it teaches:** Build an A3 dimension style, place linear and angular dimensions, add notes without destroying the measured value, give each size once.
**Data:** V-block 80 long x 50 wide x 40 high; 90° V-groove 30 wide at the top, 15 deep, 4 x 4 relief groove at the bottom, slot underneath 12 wide x 6 deep, top edges chamfered 2 x 45°. Style: base ISO-25; text height 3.5, above and aligned with the dim line; arrow size 3; extension beyond dim lines 1.5; offset from origin 1; precision 0 with trailing zeros suppressed; overall (Fit) scale 1 at 1:1. Practice: 100 x 60 x 50, V 40 wide x 20 deep, 5 x 5 relief, 14 x 8 slot, 2 x 45° chamfers. Inch: precision 3 decimals, suppress the leading zero so `0.125` reads `.125`.
**Commands:** DIMSTYLE(D); LAYER(LA) DIMENSIONS layer; DIMLINEAR(·) 80, 40, 50, 30, 15, 12, 6; DIMANGULAR(DAN) 90°; DIMEDIT(DED) fix placed text
**Rules/checks:**
- Every size appears once and only once; dimension each feature in the view where it is a visible line, never on a hidden line (slot and V go in the side view)
- overall sizes outermost so smaller dims nest inside without crossings; dimension lines ~10 mm off the view
- do not type over the measurement — use `<>` brackets to keep the measured value and add words (`<> x 4`), `%%d` = degree sign, `%%c` = diameter prefix; a V of known width and angle is fully defined but depth is kept as the size a machinist checks
- DIMLINEAR = horizontal/vertical only, DIMALIGNED = true length along a slanted edge; text height set for the printed size (3.5 mm at 1:1), overall scale 2 for a 1:2 sheet or an annotative style
- dimensions on their own thin DIMENSIONS layer; for this bootcamp dimension in model space next to the views
- zoom in and check each extension line starts at a real corner (center lines/hatches also offer endpoints); a dimension shows a wrong value if typed over or if the geometry was scaled.

### 9. sectional-view — Full section of a V-belt pulley, hatched
**What it teaches:** Replace a hidden-line view with a full section: cutting plane line with arrows and letters, half-profile mirrored, ANSI31 hatch, `SECTION A-A` label.
**Data:** Pulley Ø110; hub Ø36 x 40 long, Ø20 bore, 5 mm keyway (bottom 22.5 from the opposite side of the bore, i.e. 2.5 beyond the bore radius); web 10 thick; rim 30 wide; V-groove 18 wide at the top, 6 at the bottom, 10 deep. End view circles Ø110 rim, Ø80 rim inside, Ø36 hub, Ø20 bore, Ø90 groove bottom (hidden); radii in section: bore 10, hub outside 18, rim inside 40, rim outside 55, groove bottom 45. Practice: Ø124, Ø44 hub 45 long, Ø24 bore with 6 keyway, web 10, rim 35 wide inside Ø92, groove 18/6, 11 deep. Inch: Ø4.750, Ø1.000 bore.
**Commands:** CIRCLE(C); LINE(L) half profile; MIRROR(MI) across the axis; HATCH(H) ANSI31; HATCHEDIT(HE); MTEXT(MT) letters + SECTION A-A; DIMLINEAR/DDI.
**Rules/checks:**
- Cut only the material the plane passes through — bore and groove stay white; hidden lines behind the cut are normally left out, and visible edges behind the cut are drawn visible
- cutting plane line = chain linetype on a CUTTING-PLANE layer with thick ends, arrows pointing in the direction of view, letters naming the section, label `SECTION A-A`; ANSI31 (45° lines) is the general pattern, scale it so lines look even on the printed sheet
- all cut areas of one part get the same pattern and angle — different angles are for different parts in an assembly; keep the hatch associative so it follows the outline
- hatch fails on a gap — close the outline or select boundary objects; a full section cuts right through, a half section only one quarter (symmetrical parts). Diameters dimensioned in the section with `%%c`
- the keyway is dimensioned in the end view.

### 10. isometric-drawing — Isometric pictorial of a block with an inclined face
**What it teaches:** Isometric drafting with isoplanes, axes at 30°/90°/150°, non-isometric edges located from axis points, holes as isocircles, isometric dimensioning.
**Data:** Block 80 x 50 x 40; front face only 20 high, sloping face rises to 40 at 25 back; notch at back left 30 long x 25 deep x 15 high; Ø12 hole through the flat top, center 55 from the left end and 37.5 back from the front. Axes 30° (length), 150° (depth), 90° (height); notch directions 30°, 330°, 270°. Practice: 90 x 60 x 45, front face 23, slope reaches full height 30 back, notch 35 x 30 x 18, Ø14 hole 62.5 from left, 45 from front. Inch: 3.000 x 2.000 x 1.500, Ø.500 hole.
**Commands:** ISODRAFT + F5 isoplanes; LINE(L) with @len<angle; ELLIPSE(EL) Isocircle option; COPY(CO) @40<90; TRIM(TR); DIMALIGNED; DIMEDIT Oblique.
**Rules/checks:**
- Only lines parallel to the isometric axes are measured at true length — every other line is drawn between endpoints found on the axes; F5 cycles Left/Top/Right isoplanes, F8 Ortho snaps lines to the current isoplane's axes
- a circle on a face must be an ELLIPSE Isocircle (the option appears only with isometric drafting on) on the matching isoplane; an isometric pictorial shows only visible edges — trim the edges hidden behind faces and delete the guide box
- true isometric projection shortens axis lengths to ~82%, an isometric drawing uses full size (this lesson draws full size); it is 2D, not rotatable, not a 3D model
- dimension with DIMALIGNED along each axis then DIMEDIT → Oblique 30° or −30°, plus a text style with oblique ±30°.

### 11. title-block — A3 sheet layout, border, title block and viewport
**What it teaches:** Draw the part 1:1 in model space, build the sheet in a layout at paper size, place a locked viewport at exact scale, save the sheet as a DWT, plot to PDF.
**Data:** Plate 150 x 100 x 10, four corners chamfered 10 x 45°, 4x Ø14 holes 20 from the edges (110 apart along the length, 60 across), window 50 x 20 centered; edge view 150 x 10. Sheet: ISO full bleed A3 420 x 297 mm, landscape, plotter DWG To PDF.pc3, plot area Layout, plot scale 1:1. Border 10 mm inside: REC 10,10 → 410,287. Title block 180 x 36 at bottom right: 230,10 → 410,46; three 12 mm rows (lines at y = 22, 34); the two lower rows split into three 60 mm columns (x = 290, 350). Text: title 5 mm, labels 2.2 mm, values 3.5 mm. Fields: SCALE 1:1, UNITS mm, DWG NO. SL-011-A, MATERIAL S235JR, PROJECTION FIRST ANGLE; general note at bottom left outside the block: "General tolerances ISO 2768-m. Dimensions in mm." Practice: 180 x 120 x 12, 12 x 45° chamfers, 4x Ø18 holes 25 from edges, 60 x 24 window. Inch: ANSI B 17 x 11 in.
**Commands:** RECTANG(REC) plate/border/title-block frames; LAYOUT(LO); PAGESETUP; MVIEW(MV); MTEXT(MT); PLOT (Ctrl+P); CHAMFER(CHA) Distance + Polyline; SAVE AS *.dwt.
**Rules/checks:**
- Part always drawn at full size (1:1) in model space — the scale belongs to the viewport, never to the geometry; layout units are millimetres of paper
- delete the default viewport and make your own; activate the viewport, pick the scale, then LOCK it
- put the viewport on a non-plotting layer so its frame does not print; border and title block on a thick-lineweight BORDER layer
- title block lives in the layout, not model space; values under 2.5 mm are hard to read on printed A3 — labels ≈2 mm, values ≥3.5 mm
- title block must agree with the drawing (scale, units, projection); ISO 7200 lists title-block fields, ASME Y14.1 sets sheet sizes
- a DWT carries layers, styles, page setups and layouts so every sheet starts identical.

### 12. engineering-drawing — Final 2D project: ribbed bearing bracket
**What it teaches:** The whole workflow on one part — plan views/scale/sheet, project three views, layer every line, dimension once each, complete the title block, plot to PDF, then check against a list.
**Data:** Base 120 x 60 x 12 with R8 front corners and 2x Ø12 holes; wall 44 wide x 12 thick, R22 around a Ø24 bore whose axis is 60 above the bottom; rib 10 thick, 35 high, 35 long; overall height 82. Views at 1:1 occupy about 120 x 82, 120 x 60 and 60 x 82 mm → fits A3 with room for dimensions. Holes 25 from the front edge, 20 from each end, 80 apart. Dims: front 120, 12, 60, 82, R22, Ø24; side wall 12 and rib 35, 35; top 60, 20, 25, 80, 2x Ø12, rib 10, R8. Title block: Ribbed bearing bracket, SL-012-A, 1:1, mm, S235JR, first angle. Practice: base 140 x 70 x 14, R10 corners, 2x Ø14 holes 22 from ends and 30 from front, wall 52 wide x 14 thick, R26 around Ø28 bore 70 above bottom, rib 12 x 40 x 40. Inch: 4.750 x 2.500 x .500, R.875 boss, Ø1.000 bore, third angle. Lesson estimate 75 min.
**Commands:** LINE(L); XLINE(XL) projection; OFFSET(O); FILLET(F) R8; CIRCLE(C); TRIM(TR); DIMLINEAR; DIMCONTINUE(DCO) chained dims (20 then 80); DIMBASELINE(DBA) stacked dims from one edge; title block / PLOT.
**Rules/checks:**
- Plan the views, scale and sheet before drawing; three views in first angle (front shows boss/bore/rib width, side is the only one showing the rib triangle, top shows holes and rounded corners)
- each feature dimensioned once in its clearest view (20 and 80 as a chain via DCO; common-edge sizes stacked via DBA); every edge must be locatable from the drawing — the rib needs thickness, height and length
- no dimensions to hidden lines when another view shows the edge visible; views move only along their projection direction
- lines on the right layer (a hidden line on VISIBLE prints thick and solid — check with Properties); center lines mark every hole and axis
- text readable at printed size; title block complete and agreeing (scale, projection, material, number)
- in a section along a rib, standards usually leave the rib unhatched so it is not read as a solid wall.

### 13. polyline — Bell crank lever as one closed polyline
**What it teaches:** Build an arc-and-tangent outline, join it into one closed polyline (PEDIT/JOIN), then read its area, offset it in one go and draw a keyed bore.
**Data:** Lever 10 thick; hub R20 with Ø16 bore and 5 mm keyway; horizontal arm 70 to R12 with Ø10 hole; vertical arm 55 to R10 with Ø8 hole; R8 inside fillet; keyway sides 2.5 each side of the center line, top 10.3 above center, depth from the bottom of the bore 18.3; area ≈ 4280.7 mm². Practice: R24 hub, Ø20 bore, 6 mm keyway depth 22.8; arms 85 to R14/Ø12 and 65 to R12/Ø10; R10 fillet; area ≈ 6118.3 mm². Inch: R.875 hub, Ø.625 bore, arms 2.750 and 2.250, R.310 fillet.
**Commands:** CIRCLE(C); LINE(L) with TAN; FILLET(F) R8; TRIM(TR); PEDIT(PE) convert + Join (fuzz distance); JOIN(J); PLINE(PL) keyway; LIST (area); OFFSET(O); EXPLODE.
**Rules/checks:**
- A polyline is one object made of line and arc segments: closed, has an area, offsets in one step, and can be extruded later; JOIN needs pieces that touch end to end, PEDIT Join with a fuzz distance closes small gaps
- PEDIT Close (or Closed = Yes in Properties) if the loop is still open; trim only the outer circles — the holes stay separate closed circles and are never joined into the outline
- keep polyline width 0 for part outlines and let the layer lineweight set thickness (a wide polyline prints as a band, used for borders/section lines); Thickness extrudes in Z (legacy 3D)
- the keyway is dimensioned by its width and its depth measured from the bottom of the bore to the top of the keyway (a size a machinist can check with calipers), not from the center; check closure with LIST area.

### 14. blocks — Five slots on a mounting rail as one reusable block
**What it teaches:** Define a block with a useful base point, insert and array it, edit every copy at once in BEDIT, and export it with WBLOCK.
**Data:** Rail 200 x 40 x 8, four corners chamfered 4 x 45°; five slots 20 long x 8 wide, 30 apart, first 40 from the end; Ø9 holes 12 from each end; drawn 1:2. Slot 20 x 8 = R4 round ends whose centers are 12 apart; block name `SLOT-20x8`, base point at the slot center; inserted at 40,20, copied with Array 5 items @30,0 (last at 160,20). Dimensions: 200 x 40, 8 thick, 4x 4 x 45°, first slot at 40, spacing 4x 30, 5x 20 with R4 ends, 2x Ø9 at 12. Practice: rail 240 x 50 x 10, 5 x 45° chamfers, six slots 22 x 9 at 32 apart, Ø11 holes 14 from the ends → `SLOT-22x9`. Inch: 8.000 x 1.500 x .250, five .750 x .310 slots 1.250 apart, 2x Ø.375 holes.
**Commands:** RECTANG(REC); CHAMFER(CHA) Distance + Polyline; PLINE(PL) A for arcs, L back, CL to close; BLOCK(B) name, Pick point, Select objects, Delete; INSERT(I); COPY(CO) Array option; BEDIT(BE); WBLOCK(W); EXPLODE.
**Rules/checks:**
- A block stores geometry once and every insert is a reference — edit the definition and all copies change; pick a real base point (center or corner), never leave the default 0,0
- draw on layer 0 what should inherit the insertion layer, leave center lines on CENTER so they keep their linetype; in the definition dialog choose Delete or Convert to block, not Retain (loose objects would be duplicated)
- edit with BEDIT, never explode a copy to change one (it stops updating); give blocks unique names — when an inserted file's block name already exists, AutoCAD keeps the definition in the current drawing
- BLOCK stays inside the drawing, WBLOCK writes a block/selection to its own DWG for a shared symbol library; a dynamic block adds a linear parameter + stretch action so one definition covers every length.

### 15. first-angle-projection — T-slot guide block the ISO way, plus the projection symbol
**What it teaches:** First angle view placement by projection, and drawing the truncated-cone projection symbol in the title block.
**Data:** Block 90 x 60 x 50; T-slot through front to back, centered 35 from the left end: neck 16 wide x 10 deep from the top face, head 30 wide x 10 high below the neck; chamfer on the top right edge starting 25 from the right end and reaching the right face 35 above the base; Ø10 hole from the base up into the slot head. Top view 60 deep, hole visible as a Ø10 circle at mid-depth, head sides hidden; left view rectangle 60 x 50 with slot lines hidden at heights 30 and 40 and the chamfer at 35. Dimensions: front 90, 50, 35, 16, 30, 10, 10, 25, 35; top 60 and Ø10. Practice: 110 x 70 x 60, T-slot at 42 with 18 x 12 neck and 34 x 12 head, chamfer 30 from the right end reaching the face 42 above the base, Ø12 hole. Inch version drawn first angle too.
**Commands:** RECTANG(REC) 90 x 50; LINE(L) slot + chamfer; XLINE(XL) Ver/Hor + 45° line; TRIM(TR); CIRCLE(C) hole and symbol circles; DIMLINEAR.
**Rules/checks:**
- First angle = each view sits on the side OPPOSITE to where it is seen from: view from above goes BELOW the front view, view from the left goes on its RIGHT (right view on its left, view from below above, rear view at the far end); ISO convention (Europe, India)
- the USA uses third angle; symbol = truncated cone in two views, a trapezoid with a horizontal axis plus two concentric circles — in first angle the circles are on the RIGHT of the trapezoid (third angle: left)
- the symbol goes in the title block's projection field; without a symbol, top view below the front view means first angle
- dimensions go in the front view where the shapes are true (plus depth and hole in the top view); hidden lines in the left view because the slot is behind the left face
- AutoCAD has no 2D projection setting — VIEWSTD sets first/third angle only for views projected from a 3D model.

### 16. third-angle-projection — Clevis bracket the ASME way, and the symbol comparison
**What it teaches:** Third angle placement by projection (top above, right view on the right) and telling the third angle symbol from the first angle one.
**Data:** Base 100 x 50 x 14 with a 40 x 20 slot (R10 ends); two arms 14 thick reaching 70 above the bottom, rounded R25 around a Ø18 hole whose axis is 45 above the bottom; R5 inside fillets. Front: 100, base 14, arm 14, axis 45, slot length 40, 2x R5, hole as hidden lines ±9 about the axis; top (above): 100 x 50, arms as 14 wide strips, slot true shape 40 x 20 with R10 ends; right view: 50 x 14 base, arm sides to the 45 axis, R25 arc, Ø18 hole. Practice: base 120 x 60 x 16, 50 x 24 slot, arms 16 thick, R30, Ø22 hole axis 54, R6 fillets. Drawn third angle in both metric and inch.
**Commands:** RECTANG(REC); XLINE(XL) Ver/Hor up and across; CIRCLE(C); FILLET(F) R5; TRIM(TR); DIMLINEAR/DIMRADIUS/DIMDIAMETER.
**Rules/checks:**
- Third angle = each view sits on the side it is seen from: top ABOVE the front view, right view on the RIGHT (view from below below, from the left on the left, rear view at the end of the row); ASME convention — United States and Canada
- symbol = same truncated cone (trapezoid + two concentric circles) but with the circles on the LEFT of the trapezoid (first angle: right); symbol sits at the right end of the title row and the projection field repeats the convention in words
- without a symbol, a top view above the front view points to third angle; never mix conventions on one sheet — a part drawn in one and read in the other comes out mirrored, so the symbol belongs in every title block
- dimension each feature in the view showing its true shape (hole Ø18 in the right view where it is a circle, not the hidden lines in front; R10 slot ends in the top view); the small circle matches the narrow end of the cone.

### 17. auxiliary-view — True shape of a 45° plate by rotating the UCS
**What it teaches:** Project a partial auxiliary view from an inclined edge: rotate the UCS to the edge, draw projectors square to it, use a reference line for depths, dimension only in the true-shape view.
**Data:** Base 80 x 50 x 12 with a Ø14 hole 25 from the left end; plate of the same 12 thickness bent up at 45°, lower face starting at the bottom right corner of the base, end center 70 along the face, R25 full round ending 25 further (edge line @95<45), Ø16 hole at the end center. Auxiliary view: reference line ~30 mm out, offset 50 (= part depth); plate runs 70 from the start projector to the end-center projector; R25 circle touches both reference lines; Ø16 circle at that center; base omitted. Dimensions: aux 70, 50, R25, Ø16 (UCS rotated); front 80, 12, Ø14 at 25, 45° via DIMANGULAR. Practice: base 90 x 60 x 14, Ø16 hole 30 from the end, 14 plate at 40°, end center 80 along the plate, R30 end, Ø20 hole. Inch: 3.000 x 2.000 x .500 base, .500 plate at 45°, R1.000 end, third-angle placement.
**Commands:** RECTANG(REC) 80 x 12; LINE(L) @95<45; OFFSET(O) 12 thickness + reference line; UCS (Object option, X along the lower face; Enter to return to World); CIRCLE(C) R25 and Ø16; TRIM(TR); DIMANGULAR(DAN) 45°; DIMLINEAR in the rotated UCS.
**Rules/checks:**
- A face perpendicular to one principal plane and inclined to the other two is a line in one view and foreshortened in the others — project onto a plane parallel to the face for its true shape; projectors are PERPENDICULAR to the inclined face (rotate the UCS or set polar tracking to the plate angle)
- every distance across the auxiliary view is a depth measured from the reference line, not taken from the front view; a partial auxiliary view of the inclined feature only, broken off at the bend — anything not parallel to the plate comes out foreshortened
- holes on the incline are true circles only in the aux view, so dimension them there, not as hidden lines in the front view; the plate thickness may be given once in either view
- return the UCS to World before placing dimensions or hatches; a primary auxiliary view comes from a principal view, a secondary auxiliary view from the primary one for faces inclined to all three planes
- if the view is moved elsewhere on the sheet, mark a viewing arrow and letter on the original view; no 2D automatic auxiliary view command — build it with projectors and a reference line.

### 18. half-section-view — Flanged cover: half outside, half cut
**What it teaches:** A half section of a symmetric part — right half cut and hatched, left half exterior, center line as the only boundary; diameters dimensioned from the axis.
**Data:** Sheet 1:2. Flange Ø120 x 10 with six Ø9 holes on a Ø100 bolt circle; body Ø70 rising to 45; boss Ø30 on top → 53 overall; Ø54 cavity from below, 35 up into the body; Ø12 hole through the top. Profile radii: flange 60 x 10, body 35 up to 45, boss 15 up to 53, cavity wall 27 up to 35, hole wall 6 from 35 to 53. Dimensions: Ø120, Ø70, Ø30, 53, 10, cavity depth 35, cavity Ø54 as 27 from the axis with text `%%c54`, top view Ø100, 6x Ø9, Ø12. Hatch ANSI31 at angle 0 (pattern already 45°), scale 1.4 on this 1:2 sheet, on its own thin HATCH layer. Practice: flange Ø140 x 12, eight Ø11 holes on Ø118, body Ø84 to 52, boss Ø36 x 10, total 62, Ø66 cavity 40 deep, Ø14 top hole. Inch: Ø4.750 x .375 flange, six Ø.375 holes on Ø4.000, Ø2.750 body, Ø2.125 cavity 1.375 deep, 2.060 overall, third angle (top view above).
**Commands:** CIRCLE(C) Ø120, Ø70, Ø54, Ø30, Ø12, Ø9; ARRAYPOLAR 6 items, fill 360; LINE(L) right half profile from the axis; MIRROR(MI) exterior lines to the left; HATCH(H) ANSI31; DIMLINEAR with `%%c<>`; Properties → Ext line 1 off.
**Rules/checks:**
- A half section cuts away one quarter of a symmetric part, so one view carries half outside and half inside; works only when both halves are the same — otherwise use a full section or broken-out section
- NO hidden lines in either half (the cut half shows the inside already); no solid line on the axis — the center line is the only boundary
- the cut half goes to the RIGHT of a vertical axis (or below a horizontal one), consistently across a set; the cutting plane is often omitted in the other view
- hatch only cut material — cavities and holes stay white; interior diameters are still diameters: measure from the axis to the wall (reads 27), keep the geometry and write `%%c54`, then turn Ext line 1 off so no extension line sits on the axis
- exterior diameters across the whole view with `%%c<>`; fits appended as `<> H7`
- top view must exist for the bolt circle, and with eight holes none fall on the cutting plane.

### 19. thread-drawing — ISO 6410 screw thread on an M16 stud
**What it teaches:** The thread convention instead of a helix: thick crest, thin root, 3/4 root circle in the end view, hexagon across flats, and a metric/inch thread callout.
**Data:** Stud 80 long: M16 thread 30 long one side, hex collar 10 thick and 24 across flats, M16 thread 40 long the other side; 1.5 x 45° chamfer at each end; crest Ø16 (8 above and below the axis); M16 minor diameter 13.55 → root lines offset 1.225 inside each crest; hexagon circumscribed about R12 (24 across flats; inscribed it would be 20.8 across flats); root arc Ø13.55 over ~270°. Dimensions 30, 10, 40 above, 80 below, callout M16, hexagon 24 across flats. Practice M20 stud: 35 and 50 of thread, collar 12 thick, 30 across flats, 2 x 45° chamfers, minor diameter 16.93. Inch: 5/8-11 UNC-2A, 3.125 overall, .375 collar, .938 across flats.
**Commands:** LINE(L); CHAMFER(CHA) Distance 1.5/1.5; OFFSET(O) 1.225 for root lines; POLYGON(POL) 6 sides, Circumscribed, R12; ARC(A) Center, 270°; DIMLINEAR with text `T` → M16.
**Rules/checks:**
- ISO 6410 (ISO) / ASME Y14.6 (USA) convention — outer/crest line thick, root line thin on a THIN-type layer; end view = crest circle thick + a thin 3/4 circle for the root, and the chamfer circle is NOT drawn; the open quarter distinguishes a thread circle from a diameter
- the thread designation replaces the Ø sign (`M16`, never Ø16); metric callout = M + nominal diameter (coarse pitch when none is given — 2 mm for M16), fine adds pitch (`M16x1.5`), optional class `6g` external / `6H` internal (`M16x1.5-6g`); callout sits on a dimension across the crest lines (external), or on a leader with thread depth for a tapped hole
- internal thread is the same idea reversed — bore drawn thick, larger root thin, 3/4 circle outside the hole; in section the hatching runs up to the thick crest line; hexagons are dimensioned across flats — use Circumscribed
- POLYGON with a typed radius puts flats horizontal; a thread ending on a plain shaft is marked by a thick line across the thread; plain AutoCAD has no 2D thread command
- 3D models/STEP/STL carry smooth cylinders (cut the thread with a die after printing).

### 20. surface-finish-symbols — Ra callouts on a dovetail slide
**What it teaches:** What the surface finish symbol states, how to build it once as a block with an RA attribute, and how to place Ra values and a fit tolerance.
**Data:** Slide 100 x 60 x 50; 60° dovetail along the base opening 30 wide at the bottom face, 12 deep, flanks at 60° to the bottom (wider inside than at the mouth); Ø20 H7 bore along its length, center 32 above the base; two top edges chamfered 2 x 45°. Symbol geometry: short leg 3.6 high leaning 30° left of vertical, long leg 7.2 high leaning 30° right (60° apart), horizontal bar closing the top of the short leg, a 10 mm horizontal line from the top of the long leg for the value. Attribute: tag RA, prompt "Roughness value", default Ra 1.6, text height 2.5; block FINISH, base point at the tip. Callouts: top face Ra 1.6, dovetail flanks Ra 0.8, sides Ra 3.2. Ø20 H7 = 20.000–20.021 mm (21 µm band). Ra chart µm / µin: 0.4/16, 0.8/32, 1.6/63, 3.2/125, 6.3/250, 12.5/500. Practice: 120 x 70 x 56, 60° dovetail 34 wide 14 deep, Ø25 H7 bore 36 above the base, 2 x 45° chamfers, same three values. Inch: 63 top, 32 dovetail, 125 sides, .750 bore +.001/−.000.
**Commands:** LINE(L) views + symbol legs; ATTDEF tag RA; BLOCK(B) FINISH, base point at tip; INSERT(I) with rotation, type the value; DIMDIAMETER(DDI) text `<> H7`; DIMLINEAR; POLAR + MIRROR for the dovetail flanks.
**Rules/checks:**
- The tip touches the surface from OUTSIDE the material and may sit on an extension line; symbol text reads from the bottom or the right of the sheet, like dimension text
- the horizontal BAR means the surface must be machined (material removed), a small CIRCLE inside the V means material must not be removed, the plain check mark only states a roughness; Ra is given in micrometres on ISO drawings and microinches on ASME ones (1.6 µm = 63 µin)
- don't symbol every face — specify what needs it and cover the rest with a general note; change a value by double-clicking the block's attribute, never by exploding it
- ANSI/ISO references: ISO 1302 replaced in 2021 by ISO 21920-1, ASME Y14.36 in the US; Rz (peak-to-valley) is used where a single scratch matters, e.g. sealing faces
- H7 is an ISO 286 hole tolerance class — H puts the lower limit at nominal; append `H7` after `<>` so the measured Ø20 stays
- plain AutoCAD has no surface finish symbol command — use a block with an attribute kept in a template or block library.

### 21. oblique-drawing — Bearing block in cabinet oblique
**What it teaches:** Oblique pictorial: front face at true shape, depth receding at 45° and halved for cabinet oblique, rounded top in depth joined by tangent lines, base holes as ellipses.
**Data:** Base 110 x 50 x 14 with two Ø11 holes; upright 60 wide x 30 deep, R30 top around a Ø32 bore whose center is 55 above the bottom; upright front flush with the base front. Cabinet oblique: upright depth 30 → copy @15<45; base depth 50 → @25<45. Rounded top: tangent line joins the R30 arcs at 135° from each center (@30<135). Ø11 hole on the horizontal top face becomes an ellipse ≈11.75 long x 3.64 wide, long axis tilted 7°; hole centers 12 from the end and 10 from the back edge (= 5 along the 45° line); axis end @5.87<7, half-axis 1.82. Practice: base 130 x 60 x 16, two Ø13 holes 14 from ends and 12 from the back edge, upright 72 wide x 36 deep, R36, Ø40 bore 66 above the bottom; receding depths 18 and 30. Inch: 4.500 x 2.000 x .500, upright 2.500 wide x 1.250 deep, Ø1.250 bore, receding depths .625 and 1.000.
**Commands:** DSETTINGS(DS) polar tracking 45° (F10 toggles); COPY(CO) @len<45 to make back faces; LINE(L) join corners + tangent lines; TRIM(TR) hidden edges; ELLIPSE(EL) Center for base holes; TAN snap for the rounded top.
**Rules/checks:**
- Front face is drawn exactly as the front view (true shape); depth recedes at 45° (30° or 60° also possible) — cabinet oblique halves the depth, cavalier keeps full depth, general is between
- orient the part so its circles face forward (the whole advantage over isometric); on the rounded top join the arcs between their 135° tangent points, not at the highest points
- circles on receding faces become ellipses; pictorials show visible edges only — trim everything behind the front faces
- the pictorial itself is left undimensioned (sizes live on the orthographic views); DIST along a receding edge reads half the depth in a cabinet oblique and that is correct
- AutoCAD has no oblique drawing mode — build it from polar tracking, copies and joining lines.

### 22. 3d-modeling — Vise jaw from boxes, extrusions and holes
**What it teaches:** First solid model: primitives + UNION, a rotated UCS with a closed profile + EXTRUDE + SUBTRACT, drilled/counterbored cylinders, chamfer, volume check with MASSPROP, STL export.
**Data:** Soft jaw 100 x 40 x 20 base; wall 15 thick rising to 55 along the back (BOX 0,25,20 → @100,15,35); 90° V-groove 16 wide x 8 deep along the wall face, centered 37.5 up; two counterbored holes for M8: Ø9 through (r 4.5, h 20) and Ø15 counterbore (r 7.5, height 8, starting at z = 12 so it opens on the top face), axes 25 from each end and halfway between base front and wall (x = 25 and 75, y = 12.5); 2 mm chamfer on the top back edge. V profile UCS: origin 0,25,0, X point 0,26,0, XY-plane point 0,25,1; triangle 0,29.5 → @8,8 → @-8,8 → C; EXTRUDE 100. Volume should be close to 121 546 mm³. Practice: base 120 x 48 x 24, wall 18 thick to 66, V 20 wide x 10 deep centered 45 above the bottom, Ø11 holes 30 from the ends with Ø18 x 9 counterbores, 2 mm chamfer, wall starts 30 from the front (UCS origin 0,30,0); volume ≈ 209.3 cm³. Inch: 4.000 x 1.500 x .750, 2.250 wall.
**Commands:** BOX; UNION(UNI); UCS (3-point, Enter to return to World); PLINE(PL) closed triangle; EXTRUDE(EXT) 100; SUBTRACT(SU); CYLINDER(CYL); PRESSPULL; CHAMFER(CHA) on a solid edge; COPY(CO) @50,0; MASSPROP; STLOUT.
**Rules/checks:**
- Needs the full version of AutoCAD — AutoCAD LT opens 3D drawings but cannot create solids (lessons 22–24); an open polyline extrudes to a SURFACE, not a solid, and SUBTRACT then refuses it — close with C
- draw the profile in the right UCS (World puts it on the ground and extrudes upward) and return to World afterwards; SUBTRACT order matters — first selection is kept, second is removed
- countersinks/counterbores must start at the correct Z or they cut from the wrong face; AutoCAD keeps no feature history (not parametric) — edits mean moving faces or rebuilding
- PRESSPULL adds or removes a closed area on an existing solid in one step, saving UNION/SUBTRACT; check the volume with MASSPROP against the expected value to catch a missing subtraction
- start in the 3D Modeling workspace, SE isometric ViewCube corner, Shaded with Edges; export with STLOUT (binary) for slicers, STEP for other CAD.

### 23. 3d-to-2d — Linked drawing views from a solid with VIEWBASE
**What it teaches:** Model the part, set the projection with VIEWSTD, project a base view and aligned views on a layout with VIEWBASE, add center marks and layout dimensions, and know when FLATSHOT is the right tool.
**Data:** Ribbed base: plate 140 x 90 x 14 with R12 vertical corners and four Ø13 holes (r 6.5) 15 from the edges; Ø56 hub (r 28, height 60 from the plate top) rising to 74; Ø32 bore through; two ribs 10 thick, 40 high, profiles (UCS origin 0,50,0, X 1,50,0, XY 0,50,1) right 95.2,14 / 95.2,54 / 120,14 and left 44.8,14 / 44.8,54 / 20,14, starting 2.8 inside the hub wall. 2 mm chamfer on the hub's outer top edge with CHAMFEREDGE. Volume ≈ 263 072 mm³. Sheet 1:2; VIEWSTD first angle (inch sheet third angle → top view above), VIEWBASE options Orientation Front, Hidden lines Visible and hidden, Scale 1:2; views dimensioned 140, 90, 14, R12, 4x Ø13 at 15, Ø56, 74 overall, Ø32, ribs 40 high x 10 thick. Practice: plate 160 x 100 x 16, R14 corners, four Ø15 holes 17 from edges, Ø64 hub to 86, Ø38 bore, ribs 12 thick x 46 high stopping 22 from the plate ends; volume ≈ 382.2 cm³. Inch: 5.500 x 3.500 x .500, Ø2.250 hub to 3.000, Ø1.250 bore.
**Commands:** BOX; FILLETEDGE R12; CYLINDER(CYL); EXTRUDE(EXT) ribs; VIEWSTD; VIEWBASE (entire model, Orientation, hidden lines, scale); FLATSHOT(FSHOT); CENTERMARK; CENTERLINE; MASSPROP; CHAMFEREDGE; VIEWSECTION; SECTIONPLANE.
**Rules/checks:**
- Set VIEWSTD BEFORE VIEWBASE or the projected views land on the wrong side (top above the front view); VIEWBASE and FLATSHOT need solids or surfaces — meshes and 3D faces give no views until converted
- drawing-view lines belong to the view and follow the model — edit the model, not the lines; dimensions go on the layout where they attach to the view geometry, not in model space
- VIEWBASE views stay linked (marked out of date when the model changes), FLATSHOT is a static block in model space; FLATTEN is an Express Tool for flattening 2D geometry at different heights, not for solids
- drawing views add no center lines — use CENTERMARK / CENTERLINE; VIEWSECTION makes a section view from a VIEWBASE view and SECTIONPLANE cuts the solid live in model space
- needs the full version of AutoCAD.

### 24. exploded-view-drawing — Pulley assembly: balloons, parts list, exploded pictorial
**What it teaches:** Model an assembly as separate solids, pull parts apart along their assembly axes with 3DMOVE, number them with balloons, list them in a parts table and combine assembled views with an exploded pictorial on one sheet.
**Data:** Assembly: clevis bracket 60 wide — base 60 x 40 x 10, two arms 10 thick with R20 half-cylinder tops, pin axis 45 above the bottom, pin holes Ø12.6, two Ø9 holes in the base; headed pin shank Ø12 x 72, head Ø20 x 5; V-belt pulley Ø60 x 34.8, V groove 8 deep, bore Ø12.6; two plain washers Ø24 x 2, bore Ø12.6; hex nut 19 across flats, 10 thick. 40 mm between the arms holds two 2 mm washers, the pulley and a small gap each side. Total volume ≈ 156 380 mm³. Explode: pin 45 mm out along −X, nut 45 mm +X, pulley and washers 75 mm up +Z (each washer shifted slightly sideways). Assembled front view at 1:1 with top view below; exploded isometric upper right with no hidden lines. Mounting dims only: 75 over pin head and nut, 60 across the clevis, 45 to the pin axis. Parts list: 1/1/Clevis bracket, 2/1/Headed pin, 3/1/V-belt pulley, 4/2/Plain washer, 5/1/Hex nut. Practice: clevis base 72 x 48 x 12, 12 mm arms R24, pin axis 54; Ø16 pin 88 long with Ø26 x 6 head; Ø72 pulley with 10 deep V groove; two Ø30 x 3 washers; nut 24 across flats x 13; holes Ø16.8 for the pin and Ø11 in the base; explode pin and nut 55 out, pulley 90 up. Inch: Ø.500 pin, Ø2.250 pulley, same five items.
**Commands:** BOX; CYLINDER(CYL); REVOLVE(REV) pulley half profile; POLYGON(POL) + EXTRUDE for the nut; 3DMOVE; VIEWBASE (Select option; assembled views + exploded isometric); MLEADERSTYLE(MLS) BALLOON; MLEADER(MLD); TABLE(TB); MASSPROP.
**Rules/checks:**
- Never UNION assembly parts — each must stay a separate, selectable solid (put each part on its own layer) to be moved, counted and listed; check fits first (Ø12.6 holes for the Ø12 pin, 40 mm between arms) and that no solid overlaps another
- every part leaves along the direction in which it is assembled — one straight line each, no diagonal moves; plain AutoCAD has no automatic assembly explode — move copies with 3DMOVE
- balloons: MLEADERSTYLE type Block with the Circle source block, small dot arrowhead, leader ends inside a visible face of its own part (never on a shared edge), balloons outside the pictorial with non-crossing leaders; identical parts share one item number (both washers = 4) and the quantity column counts them, even with a balloon on each
- parts list = TABLE with columns ITEM, QTY, DESCRIPTION placed directly above the title block and aligned with its width, item numbers matching balloons one to one; an assembly sheet dimensions only the sizes needed for mounting — the exploded pictorial is not dimensioned, each part has its own detail drawing.

## Appendix - the site's command reference page (`commands.html`, not a numbered lesson)

Not one of the 24 lessons: an index of the bootcamp's commands grouped as draw, modify, dimension/annotation, layer/linetype, block, 3D modeling, layout/plot, plus function keys. Facts it states: aliases are Autodesk defaults defined in `acad.pgp`; a command with no alias must be typed in full; a localized AutoCAD runs the English name with a leading underscore (`_LINE`); type the alias and press Enter or Space. Function keys: F3 osnaps, F5 isometric planes (also Ctrl+E), F8 Ortho, F10 polar tracking, F11 osnap tracking, F12 dynamic input, Ctrl+P plot, Ctrl+Z / Ctrl+Y undo/redo. It assigns practice lessons, e.g. POLYGON/ROTATE/STRETCH/ERASE/PROPERTIES/DIST are listed with `·` (no lesson), TOLERANCE is listed under lesson 20, ARC and DIMCENTER under lesson 2, SCALE under lesson 11.
