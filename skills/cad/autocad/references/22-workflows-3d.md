# 3D Modeling Workflows — solids, surfaces, rendering, drawings, STL

Step-by-step 3D projects for AutoCAD 2026: build solids with primitives and booleans, model a real part, furnish a room, shape surfaces, light and render, turn the model into 2D drawings, export STL.

**Conventions.** Under `Command:` is what AutoCAD prints; the next line is what you type. `_M`, `_C`, `_L` are the localisation-safe keywords. Empty line = Enter. `[…]` stands for a shortened option list. Coordinates are `x,y,z` in drawing units (mm in `acadiso3D.dwt`). `Command: A → B → C` means "type B, C at each successive prompt".

**Verified** = reproduced in the AutoCAD 2026 core console (`accoreconsole` W.60.0.0, template `acadiso3D.dwt`) by `probe/wf3.lsp` (log `out/wf3.log`), plus the `STLOUT` run re-checked on `out/wf3.dwg`. Unmarked content is documented behaviour, not probe-verified. `console` notes refer to what exists in the core console — GUI-only commands are marked.

| # | Project | Main commands |
|---|---|---|
| A | Verified solids workflow | BOX, CYLINDER, SUBTRACT, PLINE, EXTRUDE, LOFT, SWEEP, REVOLVE, SLICE, -VPOINT, MASSPROP |
| B | Bracket: EXTRUDE + booleans + FILLETEDGE / CHAMFEREDGE | BOX, UNION, SUBTRACT, CYLINDER, FILLETEDGE, CHAMFEREDGE, SOLIDEDIT |
| C | Table / chair / room kit | POLYSOLID, BOX, CYLINDER, COPY, -GROUP, BLOCK, -VIEW |
| D | Surfaces: loft, network, sculpt | LOFT, SURFNETWORK, SURFSCULPT, PLANESURF, THICKEN, SURF* |
| E | Visual style, materials, lights, render | VSCURRENT, MATLIB, MATERIALATTACH, POINTLIGHT, SUNSTATUS, RENDERPRESETS, RENDER |
| F | 3D → 2D drawings | VIEWBASE, VIEWPROJ, FLATSHOT, SOLPROF, SOLVIEW, SOLDRAW, SECTION |
| G | STL export for 3D printing | STLOUT, SOLIDEDIT, MASSPROP, FACETRES |
---

## A. Project A — verified solids workflow (verified in AutoCAD 2026 core console)

**Builds:** 5 solids in `wf3.dwg` — a 1000 × 1000 × 500 box (see A1 for the boolean quirk), an extruded L-profile, a lofted frustum, a swept pipe, a revolved ring — plus the path line left in the drawing (6 entities total). Template `acadiso3D.dwt`, units mm. Per-solid volumes and bounding boxes were read back from `wf3.dwg` with MASSPROP.

### A0. Session setup

```lisp
(setvar "CMDECHO" 0) (setvar "OSMODE" 0) (setvar "FILEDIA" 0) (setvar "CMDDIA" 0)
(setvar "INSUNITS" 4) (setvar "MEASUREMENT" 1) (setvar "DELOBJ" 1)
```

`DELOBJ 1` = delete the defining 2D curves after EXTRUDE/REVOLVE/SWEEP/LOFT (set 0 or 2 to keep them). Snaps off because every point is typed.

### A1. Solid 1 — BOX minus CYLINDER

```
Command: BOX
Specify first corner or [Center]: 0,0,0
Specify other corner or [Cube/Length]: 1000,1000
Specify height or [2Point]: 500
Command: CYLINDER
Specify center point of base or [3P/2P/Ttr/Elliptical]: 500,500,500
Specify base radius or [Diameter]: 200
Specify height or [2Point/Axis endpoint]: 600
Command: SUBTRACT
Select solids, surfaces, and regions to subtract from ..
Select objects: <box>   1 found
Select objects:
Select solids, surfaces, and regions to subtract ..
Select objects: <cylinder>   1 found
Select objects:
```

SUBTRACT's prompt order is **targets first**, Enter, **tools second**, Enter — the reverse of what most people expect. In scripted form the probe built two single-entity selection sets and called `(vl-cmdf "_.SUBTRACT" ss1 "" ss2 "")`.

> **Quirk found in the verified run:** the cylinder starts at z = 500, exactly the box's top face, and rises 600. It only *touches* the box, so SUBTRACT succeeds, consumes the cylinder, and leaves the box intact — MASSPROP on the result gives volume 500,000,000 = 1000 × 1000 × 500. To cut a real Ø400 hole, start the cylinder inside the solid: `CYLINDER → 500,500,400 → 200 → 700` (through) or `…,0 → 200 → 520` (blind).

### A2. Solid 2 — closed PLINE + EXTRUDE

```
Command: PLINE
Specify start point: 2000,0
Current line-width is 0
Specify next point or [Arc/Halfwidth/Length/Undo/Width]: 3000,0
Specify next point or [Arc/Close/Halfwidth/Length/Undo/Width]: 3000,200
Specify next point or [Arc/Close/Halfwidth/Length/Undo/Width]: 2200,200
Specify next point or [Arc/Close/Halfwidth/Length/Undo/Width]: 2200,1000
Specify next point or [Arc/Close/Halfwidth/Length/Undo/Width]: 2000,1000
Specify next point or [Arc/Close/Halfwidth/Length/Undo/Width]: _C
Command: EXTRUDE
Select objects to extrude or [MOde]: <the polyline>   1 found
Select objects:
Specify height of extrusion or [Direction/Path/Taper angle/Expression]: 300
```

An L-section 1000 long × 200 thick, extruded 300 up. The profile must be closed and planar; EXTRUDE options: `D` direction (two points), `P` path, `T` taper angle, `MO` mode (Solid/Surface).

### A3. Solid 3 — LOFT between two circles at different elevations

2D draw commands always draw at `ELEVATION` (z of the current UCS), so set the sysvar instead of typing z:

```
Command: (setvar "ELEVATION" 0)
Command: CIRCLE       → 4000,500  → 300         (bottom section)
Command: (setvar "ELEVATION" 800)
Command: CIRCLE       → 4000,500  → 150         (top section)
Command: (setvar "ELEVATION" 0)
Command: LOFT
Select cross sections in lofting order or [POint/Join multiple edges/MOde]: <both circles>   2 found
Select cross sections in lofting order or [POint/Join multiple edges/MOde]:
 2 cross sections selected
Enter an option [Guides/Path/Cross sections only/Settings] <Cross sections only>:
```

Select the sections in order (bottom → top); they must all be closed to loft a solid, otherwise use the `MOde` option → Surface. The default answer Enter accepts `<Cross sections only>` and lofts straight between the sections.

### A4. Solid 4 — SWEEP a circle along a line

```
Command: LINE      → 5200,0  → 6000,0  → Enter        (path)
Command: CIRCLE    → 5200,0  → 100                    (profile)
Command: SWEEP
Select objects to sweep or [MOde]: <the circle>   1 found
Select objects:
Select sweep path or [Alignment/Base point/Scale/Twist]: <the line>
```

Profile at the path start, perpendicular to it → a straight pipe. Options: `B` base point, `S` scale, `T` twist (degrees), `A` alignment (keeps profile perpendicular). For paths with arcs `A` = Yes is usually what you want.

### A5. Solid 5 — REVOLVE a closed profile

```
Command: PLINE
Specify start point: 7000,0
… points: 7300,0 → 7300,100 → 7150,100 → 7150,400 → 7000,400 → _C
Command: REVOLVE
Select objects to revolve or [MOde]: <the profile>   1 found
Select objects:
Specify axis start point or define axis by [Object/X/Y/Z] <Object>: 7000,0
Specify axis endpoint: 7000,1000
Specify angle of revolution or [STart angle/Reverse/Expression] <360>: 360
```

The axis is the line through the two typed points (here the profile's left edge, so the ring has no hole). `O` object axis, `X`/`Y`/`Z` for UCS axes. Profile and axis must be coplanar.

### A6. SLICE, view, mass properties, save

```
Command: SLICE
Select objects to slice: <the box/cylinder solid>   1 found
Select objects:
Specify slicing plane by [Object/Zaxis/View/XY/YZ/ZX/3points] <3points>: _XY
Specify a point on the XY-plane <0,0,0>: 0,0,300
Specify a point on desired side or [keep Both sides] <Both>: _B
Command: -VPOINT     → 1,-1,1
Command: ZOOM        → _E
Command: MASSPROP
Select objects: <all 3DSOLIDs>   5 found
Select objects:
Write analysis to a file? [Yes/No] <N>: _N
Command: SAVEAS
Enter file format [R14/.../2018(LT2018)/Standards/DXF/Template] <2018>: 2018
Save drawing as <...>: C:/work/wf3.dwg
```

`_B` keeps **both** halves; here the plane at z = 300 grazes the extruded L-profile's top face, so nothing is split and the count stays 5 — slice a solid the plane really crosses to see the count grow. `_XY` + a point defines a horizontal plane at z = 300 (alternatives: `ZA` Z-axis, `3` three points, `YZ`, `ZX`, `V` view, `O` object). Verified MASSPROP for the whole set: Mass/Volume 814,559,716.9735, bounding box X 0–7300, Y −100–1000, Z −300–800, centroid (1860.75, 438.87, 224.25) — the Z range comes from the ring (±300) and the loft top (800), the Y range from the pipe (±100) and the box (1000).

| # | Solid (read back from wf3.dwg) | Volume | Built by |
|---|---|---|---|
| 1 | 1000×1000×500 box, x 0–1000, y 0–1000, z 0–500 (boolean left it intact) | 500,000,000 | BOX, CYLINDER, SUBTRACT |
| 2 | L-section extrusion, 1000×1000 footprint, 300 high | 108,000,000 | PLINE(_C), EXTRUDE |
| 3 | Lofted frustum r300 → r150, 800 high, centred 4000,500 | 131,946,891 | CIRCLE at ELEVATION 0/800, LOFT |
| 4 | Pipe r100, length 800 along +X at y = z = 0 | 25,132,741 | LINE + CIRCLE, SWEEP |
| 5 | Revolved ring about the line x = 7000, y-axis: x 6700–7300, y 0–400, z ±300 | 49,480,084 | PLINE(_C), REVOLVE 360 |

**Final counts (verified):** 5 solids, 6 entities all told (the sweep path LINE remains), `(ssget "_X" '((0 . "3DSOLID")))` length 5.

### A-gotchas

| Symptom | Cause / fix |
|---|---|
| Everything draws flat at z = 0 | PLINE/CIRCLE/RECTANG take 2D points only; set `ELEVATION` before drawing, or draw on a UCS |
| EXTRUDE/REVOLVE says "not closed" | Profile has a gap — PLINE `_C` or close the contour; check with LIST |
| SUBTRACT does nothing | Wrong order: targets first + Enter, then tools + Enter; the tool must actually intersect the target |
| LOFT makes a surface, not a solid | One section is open, or LOFT mode is Surface; closed planar sections, default mode |
| BOOLEAN result looks wrong | Coplanar faces or touching edges; nudge a face or model solids that overlap slightly |
| MASSPROP stops at "Press ENTER to continue" | Normal paging; in scripts pass `""` or accept, then answer the file prompt `N` |
| SLICE removed the wrong half | Answer `B` to keep both, then ERASE the unwanted piece; pick the point on the side to keep otherwise |
| Source curves vanish after 3D command | `DELOBJ 1` (default in probe); set `DELOBJ 0` to keep defining geometry |

---

## B. Bracket / part with EXTRUDE + booleans + fillet / chamfer edges

**Part:** 80 × 60 mm mounting plate, 8 mm thick, with a 40 mm upright wall at the rear, two Ø8 holes in the plate, R6 fillets on the two outer upright edges, 2 × 45° chamfer on the top edges. Dimensions in mm.

```
Command: BOX       → 0,0,0  → 80,60  → 8            (base plate)
Command: BOX       → 0,0,8  → 80,8   → 40           (upright, back edge at y = 0)
Command: UNION
Select objects: <both boxes>  2 found
Select objects:
Command: CYLINDER  → 20,35,0  → 4  → 20             (Ø8 hole through plate)
Command: CYLINDER  → 60,35,0  → 4  → 20
Command: SUBTRACT
Select solids, surfaces, and regions to subtract from ..   <the unioned bracket>   1 found
Select objects:
Select solids, surfaces, and regions to subtract ..        <both cylinders>   2 found
Select objects:
```

Cylinders start at z = 0 and run 20 up, cleanly through the 8 mm plate. Two holes can be selected in one SUBTRACT pass.

**Fillets and chamfers on edges.** `FILLETEDGE` and `CHAMFEREDGE` are in the command catalogue but need edges picked on screen — GUI operations in practice. Flow: `FILLETEDGE` → `R` (Radius) → radius value (6) → select the edge(s) (click; or `C` Chain to follow tangent edges) → Enter → Enter to accept. `CHAMFEREDGE` → `D` (Distance) → two distances (2, 2) → select edges → Enter.

| Command | What it does | Options / notes |
|---|---|---|
| `FILLETEDGE` | rounds selected solid edges | Radius, Chain, Loop; radius must be smaller than the smallest adjacent face |
| `CHAMFEREDGE` | bevels selected solid edges | Distance, Angle, Chain |
| `SOLIDEDIT` | face / edge / body editing: extrude, move, rotate, offset, taper, copy, colour, separate, shell, clean, check | `_B` body → `_C` clean, `_CH` check; works headless |
| `PRESSPULL` | pushes/pulls a face or bounded area by a distance | good for moving an existing face instead of rebuilding |
| `IMPRINT` | imprints 2D geometry onto a solid face | creates edges to extrude or fillet |
| `INTERFERE` | reports interference between solids | GUI; "Create interference solids" |
| `SECTION` | section region from plane ∩ solids | 3points/XY/YZ/ZX; keeps the plane as a region |
| `INTERSECT` | keeps only the common volume | opposite of SUBTRACT for two solids |
| `OFFSETEDGE`, `XEDGES` | offset an edge; extract wireframe edges | reference geometry |

**Headless-friendly alternative for rounded parts:** fillet the 2D profile *before* extruding — `PLINE` → `FILLET` (`R` → radius → pick the two segments; AutoCAD converts the polyline corners), then `EXTRUDE`. Vertical edges get fillets by modelling that profile, horizontal edges need the 3D commands or a second extrusion + `INTERSECT`.

**Troubleshooting**

| Problem | Fix |
|---|---|
| SUBTRACT leaves a skin or fails | Cylinder exactly flush with a face: start it 1 mm inside the solid; check with `SOLIDEDIT` → Body → `CH` (check) |
| "At least one object must be selected" | Wrong pick order in SUBTRACT/UNION; re-read the prompt — targets first |
| FILLETEDGE preview fails | Radius too large for the edge length or adjacent fillet; reduce or fillet in 2D first |
| Part is a surface, not a solid | Open profile or `MOde = Surface` in EXTRUDE; `CONVTOSOLID` or rebuild closed |
| Need to move one face only | `SOLIDEDIT` → Face → Move, or `PRESSPULL` on the face |
| Booleans slow with many solids | `UNION` in stages; avoid thousands of facets; keep `ISOLINES` low while modelling |

---

## C. Table / chair / room 3D kit

All in millimetres at real size; one layer per furniture type (FURN-TABLE, FURN-CHAIR, A-WALL-3D, A-FLOOR) keeps `VSCURRENT`/render assignment and later `FLATSHOT`/`VIEWBASE` clean.

**Room shell**

| Part | Command | Example input |
|---|---|---|
| Walls (closed loop, 100 thick, 2700 high) | `POLYSOLID` | `H` 2700 → `W` 100 → rectangle corners 0,0 → 6000,4000 → Enter; option `_O` object converts an existing polyline, `_A` align to curve |
| Walls alternative | `BOX` + `SUBTRACT` | box 6000×4000×2700 minus inner box 5800×3800×2700 offset 100 — leaves floor and ceiling; slice at z 0 and 2700 |
| Floor slab | `BOX` | 0,0,−150 → 6000,4000 → 150 |
| Window / door opening | `BOX` + `SUBTRACT` | opening box 900 wide × 2100 high spanning the wall thickness, then `SUBTRACT` |
| Ceiling / roof | `BOX` or `PLANESURF` | rests at z 2700 |

**Table (1200 × 800 × 750) and four chairs**

| Part | Command | Example |
|---|---|---|
| Table top | `BOX` | 0,0,720 → 1200,800 → 30 |
| Legs ×4 | `CYLINDER` | 60,60,0 → 25 → 720; repeat at 1140,60 / 60,740 / 1140,740 |
| Chair seat | `BOX` | 0,0,430 → 450,450 → 40 |
| Chair back | `BOX` | 0,410,470 → 450,450 → 450 |
| Chair legs | `BOX` ×4 | 20×20×430 corners |
| Four chairs | `COPY` | copy the whole chair 800 apart, or `-ARRAY` (rectangular) |

Move each finished part with `MOVE` using a base point and `@x,y,z` displacement. Assemble, then `GROUP` (or `-GROUP`) the chair so it selects as one; `-GROUP` works in scripts.

**Kit organisation**

- `-VIEW S <name>` saves the current view (e.g. ISO, PLAN, ENTRY) and `-VIEW R <name>` restores it; `VIEW` is the dialog version.
- `BLOCK`/`-BLOCK` a chair or table definition and `-INSERT` copies — one edit updates every copy (redefine the block).
- `WBLOCK` a finished piece into its own DWG to reuse across projects.
- `VSCURRENT` → `_C` (Conceptual) or `_R` (Realistic) to show it properly; `ZOOM _E` to frame everything.
- `3DORBIT` / `3DPAN` / `3DZOOM` for free viewing; `-VPOINT 1,-1,1` for the isometric direction in scripts.
- `3DALIGN`, `MIRROR3D`, `3DROTATE`, `3DARRAY` are partly GUI/limited in the core console — prefer `COPY`/`MOVE`/`ROTATE` on a UCS, or `ALIGN`.

---

## D. Surfaces — LOFT, SURFNETWORK, sculpting to a solid

Surfaces are zero-thickness NURBS patches; surfaces that close a volume can be converted to a solid with `SURFSCULPT`, or given thickness with `THICKEN`.

```
;; conceptual 2×2 curve grid over a 2000 × 1500 bay, height 0..600
Command: SPLINE   → 0,0,0   → 700,120,250 → 1400,80,420 → 2000,0,600     (U1)
Command: SPLINE   → 0,1500,0 → 700,1400,200 → 1400,1450,380 → 2000,1500,500 (U2)
Command: SPLINE   → 0,0,0   → 120,700,180 → 90,1400,300 → 0,1500,0       (V1)
Command: SPLINE   → 2000,0,600 → 1900,700,520 → 1950,1400,430 → 2000,1500,500 (V2)
Command: SURFNETWORK
Select curves in the U direction: <U1, U2>  2 found
Select curves in the U direction:
Select curves in the V direction: <V1, V2>  2 found
Select curves in the V direction:
```

A 4-curve network gives a smooth saddle-like patch spanning edge to edge of the bay. Then close it into a solid:

```
Command: PLANESURF   → <pick the 4 boundary edges>   (base cap, z = 0)
Command: SURFSCULPT  → <the network surface + both caps>   → solid if the shell is watertight
Command: MASSPROP    → checks volume/bounding box; a surface reports area, not volume
```

| Command | What it does | Key options / notes |
|---|---|---|
| `LOFT` | surface or solid between cross sections | set the mode option to Surface for an open result; `Guides`, `Path` shape the loft |
| `SURFNETWORK` | surface from U and V curve sets | curves must actually intersect; first set U, Enter, then V |
| `SURFBLEND` | blend surface between two existing surfaces | continuity G0/G1/G2 |
| `SURFPATCH` | caps an open edge loop with a patch | pick edges of one open boundary |
| `SURFOFFSET` | parallel surface at a distance | solid option creates a closed body directly |
| `SURFFILLET` | rounded surface between surfaces | radius option; trim/no-trim |
| `SURFTRIM` / `SURFUNTRIM` / `SURFEXTEND` | trim where surfaces meet; restore; lengthen | trimming needs intersecting geometry |
| `SURFEXTRACTCURVE` | isoline curve from a surface/solid face | U or V direction |
| `THICKEN` | surface → solid with thickness | positive/negative side matters |
| `SURFSCULPT` | trims and unions surfaces bounding a volume into a solid | the fastest surface→solid for caps + patch |
| `CONVTOSURFACE` / `CONVTOSOLID` | convert mesh/thickness objects | `CONVTOSOLID` needs watertight meshes |
| `CONVTONURBS` | surface/solid/mesh → NURBS surface | for CV editing: `CVSHOW`, `CVADD`, `CVREMOVE`, `CVREBUILD`, `3DEDITBAR` |
| `PLANESURF` | flat surface from points/edges/object | `O` object, or pick closed boundary edges |
| `RULESURF`, `TABSURF`, `EDGESURF`, `REVSURF` | legacy mesh surfaces between curves/along a path/revolving | mesh density via `SURFTAB1`, `SURFTAB2` |
| `ANALYSISZEBRA`, `ANALYSISCURVATURE`, `ANALYSISDRAFT` | surface quality analysis | GUI-coloured display |

Gotchas: SURFNETWORK needs the curves to meet (snap endpoints); `SURFSCULPT` fails if the shell has gaps — close open boundaries with `SURFPATCH` and retry; surfaces report area, not volume, in MASSPROP until thickened or sculpted; `DELOBJ` decides whether the defining curves are consumed.

---

## E. Visual style, materials, lights, render

**Display first** (fast, works everywhere):

| Command / sysvar | Use |
|---|---|
| `VSCURRENT` | visual style: `_2` 2D Wireframe, `_W` Wireframe, `_H` Hidden, `_C` Conceptual, `_R` Realistic, `_S` Shaded, `_G` Shades of Gray, `_K` Sketchy, `_X` X-ray |
| `SHADEMODE` | older synonym for the same settings; scriptable |
| `FACETRES` | 0.01–10, tessellation smoothness of curved solids in shaded/hidden views (0.5 default; raise to 2–5 for final views) |
| `ISOLINES` | number of isolines drawn on curved solids in wireframe (4 default; 0 hides them) |
| `DISPSILH` | 1 draws silhouette curves in wireframe/hidden views (nice for 3D printing previews) |
| `VIEWRES` | circle/arc tessellation (e.g. 2000, 10000) |
| `VSLIGHTINGQUALITY`, `VSSHADOWS`, `VSMATERIALMODE`, `VSEDGES`, `VSFACEHIGHLIGHT` | visual-style internals |
| `HIDE` | hidden-line removal of the current view |

**Materials**

| Command | Use |
|---|---|
| `MATLIB` / `MATERIALS` | open the materials library/browser; drag a material onto objects or apply to selection |
| `MATEDITOROPEN` | materials editor for the active material |
| `MATERIALATTACH` | attach a material **by layer** — the practical route for a kit (steel on layer STEEL, oak on OAK) |
| `MATERIALMAP` | copy/box/planar mapping coordinates |
| `CMATERIAL` | current material for new objects (default ByLayer) |
| `MATERIALS` | legacy materials library/editor pair; `CMATERIAL` shows the current one |

**Lights, sun, camera**

| Command / sysvar | Use |
|---|---|
| `POINTLIGHT`, `SPOTLIGHT`, `DISTANTLIGHT`, `WEBLIGHT` | create lights (intensity, colour, attenuation, hotspot/falloff) |
| `LIGHTLIST` | Lights in Model palette; on/off per light |
| `SUNSTATUS` | 1 turns the sun on (default 0); `SUNPROPERTIES` sets date/time/location; `GEOGRAPHICLOCATION` sets latitude/longitude |
| `LIGHTINGUNITS` | 0 generic, 1 American (footcandles), 2 International/SI photometric (default 2) |
| `DEFAULTLIGHTING` / `DEFAULTLIGHTINGTYPE` | default lighting used when no lights exist (1 = on); type 0 = distant, 1 = point |
| `CAMERA` | creates a camera object with target and lens; set `PERSPECTIVE` 1 for a true perspective view |
| `RENDEREXPOSURE` (`RENDERENVIRONMENT`) | exposure, background, fog in the Render Environment palette |

**Render**

| Command | Use |
|---|---|
| `RENDERPRESETS` (`RPREF`) | Render Preset Manager: pick or edit presets (Draft / Low / Medium / High / Presentation style levels) |
| `RENDER` (`RR`) | render the current view with the current preset |
| `RENDERWIN` / `RENDERWINDOW` | show the last render / the render window |
| `RENDERLEVEL`, `RENDERTIME`, `RENDERTARGET`, `RENDERUSERLIGHTS`, `RENDERLIGHTCALC` | draft/quality controls: sample level, time budget, viewport vs window, use scene lights, light calc |
| `RENDERONLINE`, `SHOWRENDERGALLERY` | Autodesk online rendering (needs sign-in) |
| `ANIPATH`, `3DFLY`, `WALKFLYSETTINGS` | camera animation along a path / walk-through |
| `3DPRINT`, `3DPRINTSERVICE` | send a 3D model to Autodesk Print Studio / print service |

**Setup order that avoids rework:** 1) `ZOOM _E`, `-VIEW S PERSP`, `VSCURRENT _C` to check geometry. 2) Layers named by material; `MATLIB` pick materials; `MATERIALATTACH` by layer. 3) `LIGHTINGUNITS 2`; `SUNSTATUS 1` + `SUNPROPERTIES` for daylight; one `POINTLIGHT`/`SPOTLIGHT` for interior fill. 4) `CAMERA` + `PERSPECTIVE 1`, frame the shot. 5) `RENDERPRESETS`: duplicate a preset, set quality and output size. 6) `RENDER`; adjust `RENDEREXPOSURE` and repeat. Gotchas: with no lights the render uses flat default lighting; `RENDER` is GUI-only (absent from the core console); raise `FACETRES` before rendering to kill faceted silhouettes; render settings never change the model.

---

## F. 3D → 2D drawings: VIEWBASE, FLATSHOT, SOLPROF

| Method | Where it runs | Result | Associative to the model | Console |
|---|---|---|---|---|
| `VIEWBASE` (+ `VIEWPROJ`, `VIEWSECTION`, `VIEWDETAIL`, `VIEWEDIT`, `VIEWUPDATE`) | layout tab | drawing views (hidden lines, dimensions, sections) of the model | yes — `VIEWUPDATE` after edits | no (GUI) |
| `FLATSHOT` | model or paper space | a **block** of 2D lines/arcs from the current view, with hidden lines | no (re-run to refresh) | no (GUI) |
| `SOLPROF` (+ `SOLVIEW`, `SOLDRAW`) | layout viewport (SOLVIEW creates them) | profile blocks on `PV-<handle>` / `PH-<handle>` layers plus visible/hidden line work | no | no (GUI) |
| `SECTION` | anywhere | a region at the cutting plane | no | yes |
| `SECTIONPLANE` / `LIVESECTION` | anywhere | live section object cutting the 3D display | yes | GUI |

**VIEWBASE (recommended for new work).** Switch to a layout tab → `VIEWBASE` → choose "Model space" (or "File") → pick a base orientation (Top/Front/Right/Iso) → place the base view → `VIEWPROJ` and drag to the right/front to place projected views (shows hidden lines by default) → `VIEWSECTION` for a section through the part → `VIEWEDIT` to change scale, style, visibility; `VIEWUPDATE` after the 3D model changes. The views live as one associative VIEWBASE object per view; the parent model can be in the same DWG or an external DWG. Scale per view (e.g. 1:2), view style (Hidden lines / Shaded with edges / Wireframe) are set in the Drawing View Style. `VIEWDETAIL` adds enlarged circles.

**FLATSHOT (quick, any space).** Set the 3D view you want (e.g. `-VPOINT 1,-1,1`, `ZOOM _E`) → `FLATSHOT` → select the 3D objects → Enter → in the dialog: Representation = Current view (or All), Foreground lines / hidden lines colour+linetype, "Show obscured lines" on for hidden geometry → Create/Insert at a scale → the result is an unnamed block placed at the insertion point; `EXPLODE` it to edit individual lines. Hidden lines come in on their own linetype; set them to a dashed layer with MATCHPROP afterwards if needed.

**SOLPROF (viewport profiles).** `TILEMODE 0` → create a layout viewport with `MVIEW`, enter with `MSPACE`, set the view (`-VPOINT`, `ZOOM nXP`) → `DISPSILH 1` → `SOLPROF` → select the solids → "Display profile lines along tangents? [Yes/No]" → "Delete tangential edges? [Yes/No]" → `PSPACE`. Each solid's visible profile becomes a block on layer `PV-<handle>` and the hidden lines on `PH-<handle>`; freeze/fade the `PH-` layers as needed. `SOLVIEW` automates viewport creation (top/front/right/iso) and `SOLDRAW` generates the visible and hidden lines (and hatches sections) in those viewports; `SOLDRAW` reruns after model changes.

**Section views.** `SECTION` → select solids → define the plane (`3points`, `XY`, `YZ`, `ZX`, `Object`, `View`, `Zaxis`) → the intersection is left as a `REGION` you can hatch. `SECTIONPLANE` is the interactive live section (drag the grips); `LIVESECTION` toggles it.

**Sheet recipe.** Layout A3 with `PAGESETUP` → one `VIEWBASE` Top view at 1:1 top-left, `VIEWPROJ` for Front (below) and Right (beside), `VIEWPROJ` Iso top-right (shaded with edges), `VIEWSECTION` through the holes, title block and dimensions in paper space (section 21-B). Check that the view scale matches the `SCALE 1:2` note. Gotchas: `FLATSHOT` output is a block — dimensions on it work but editing means exploding; `SOLPROF` only works inside a paper-space viewport (not in model space); `VIEWBASE` ignores model-space layers for linework unless the view style says otherwise; `-VPOINT` + `ZOOM _E` before FLATSHOT so the "current view" is the one you want.

---

## G. Export STL for 3D printing (STLOUT verified)

```
Command: STLOUT
Select solids or watertight meshes: ALL
6 found
1 was filtered out
Select solids or watertight meshes:
Create a binary STL file? [Yes/No] <Y>: _Y
Enter STL file name <C:\Users\...\Documents\wf3.stl>: C:/work/wf3.stl
```

Verified run on `out/wf3.dwg`: 6 objects found, the LINE filtered out, all 5 solids written to one binary STL — 404 triangles, 20,284 bytes, extents 7300 × 1100 × 1100 as written, header "AutoCAD solid". So `STLOUT` accepts **multiple solids and writes them into a single file**; a slicer that expects one closed body per file will object, so export one part at a time (select a single solid, or give it its own DWG) or `UNION` the parts into one watertight solid first.

| Step | Command | Check |
|---|---|---|
| 1. One watertight solid | `UNION` / `SUBTRACT`, remove stray surfaces | `SOLIDEDIT` → Body → `CH` (Check) reports "valid 3D solid" |
| 2. Real units | model at 1:1 in mm (`INSUNITS 4`) | `MASSPROP` bounding box in mm; STL carries no units — slicer assumes mm |
| 3. Smooth curves | `FACETRES` 2–5 before export | more triangles = smoother cylinder walls; file grows |
| 4. Sanity volume | `MASSPROP` → volume compared with CAD volume | a hollow or open result shows as zero/odd volume |
| 5. Export | `STLOUT` → binary `Y` → path; or `EXPORT` → file type `Lithography (*.stl)` | file opens in a viewer |
| 6. Optional service | `3DPRINT` (Print Studio) / `3DPRINTSERVICE` | GUI; needs sign-in for the service |

Gotchas: STL triangulates curved surfaces — `FACETRES 0.5` on a Ø400 hole looks polygonal on the print; `STLOUT` runs with `FILEDIA 0` (the file name comes from the prompt); ASCII STL is larger but readable ("solid"/"endsolid" text), choose `N` at the binary prompt; geometry in inches prints 25.4× too small unless the slicer is told; overlapping solids in one STL are usually repaired by the slicer, but better to boolean them first.

---

## Appendix — headless scripting notes for 3D

- Select solids by DXF type: `(ssget "_X" '((0 . "3DSOLID")))` — the probe used it for SLICE, MASSPROP and the final count. `(entlast)` after each command gives the new solid; `(ssadd e ss)` accumulates targets and tools for SUBTRACT/UNION.
- For SWEEP the path goes in by ename: `(vl-cmdf "_.SWEEP" profileSS "" pathEname "")`; LOFT takes both sections in one selection set (selection order matters) and two Enters.
- 2D commands (PLINE, CIRCLE, RECTANG) take x,y only — set `ELEVATION` for z and reset it to 0 afterwards.
- `-VPOINT 1,-1,1` + `ZOOM _E` after modelling; `SHADEMODE`/`VSCURRENT` exist in the console; `RENDER`, `VIEWBASE`, `FLATSHOT`, `SOLPROF`, `SOLVIEW`, `SOLDRAW`, `SECTIONPLANE` and edge picking in `FILLETEDGE`/`CHAMFEREDGE` are GUI-only in practice.
- `MASSPROP` pages its output; answer the trailing "Write analysis to a file?" with `N` (as the probe did).
