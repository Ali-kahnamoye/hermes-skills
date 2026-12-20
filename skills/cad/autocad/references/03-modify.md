# 03 — Modify Commands

Editing, transformation and cleanup commands for AutoCAD 2026 (R25.1): commands, prompt sequences, options, system variables, gotchas. Lines marked **(verified)** are literal prompt/result text captured from the AutoCAD 2026 core console (accoreconsole) on this install; other prompt text is standard AutoCAD behaviour. Aliases are from acad.pgp.

## 1. Command map

| Command (alias) | Purpose | Key options | Console |
|---|---|---|---|
| `MOVE` (`M`) | displace objects | base point / Displacement | yes |
| `COPY` (`CO`, `CP`) | copy objects | Displacement, Multiple, **Array** | yes |
| `ROTATE` (`RO`) | rotate about a base point | Copy, Reference | yes |
| `SCALE` (`SC`) | uniform scale | Copy, Reference | yes |
| `MIRROR` (`MI`) | mirror copy | erase source Yes/No | yes |
| `OFFSET` (`O`) | parallel copies | Through, Erase, Layer, Multiple | yes |
| `ARRAY` (`AR`), `-ARRAY` (`-AR`) | arrays (2012+) | Rectangular/Polar; path via `ARRAYPATH` | yes |
| `ARRAYRECT`, `ARRAYPOLAR`, `ARRAYPATH`, `ARRAYEDIT`, `ARRAYCLOSE` | array variants; edit associative array | levels, path, align; `Select array:` | prompts exist |
| `TRIM` (`TR`), `EXTEND` (`EX`) | trim / extend | mOde, Project, Edge, eRase, Crossing, Undo | yes |
| `FILLET` (`F`), `CHAMFER` (`CHA`) | round / bevel corners | Radius/Distance, Angle, Method, Polyline, Trim, mUltiple | yes |
| `JOIN` (`J`), `BREAK` (`BR`), `BREAKATPOINT`, `REVERSE` | join / break / split / reverse direction | First point; break point | yes (`BREAKATPOINT` via `vl-cmdf`) |
| `STRETCH` (`S`), `LENGTHEN` (`LEN`) | stretch; change length / arc angle | crossing window; DElta, Percent, Total, DYnamic, Angle | yes |
| `EXPLODE` (`X`), `XPLODE` | explode compound objects | XPLODE: Color, LAyer, LType, LWeight, Inherit, Explode | yes |
| `ERASE` (`E`, `DELETE`), `OOPS` | erase; restore last erased set | — | yes |
| `ALIGN` (`AL`) | align by 1–3 point pairs | Yes/No scale | yes |
| `OVERKILL` | delete duplicate/overlapping geometry | dialog | no (`Unknown command`) |
| `PEDIT` (`PE`), `SPLINEDIT` (`SPE`), `HATCHEDIT` (`HE`) | edit polyline / spline / hatch | see §12 | yes |
| `CHPROP`, `CHANGE` (`-CH`) | change properties | see §13 | yes |
| `MATCHPROP` (`MA`, `PAINTER`), `PROPERTIES` (`CH`, `MO`, `PR`, `PROPS`) | copy properties; properties palette | Settings | no |
| `DRAWORDER` (`DR`), `TEXTTOFRONT`, `HATCHTOBACK` (`HB`) | display order | Front/Back/Above/Under; Text/Dimensions/Leaders/All | yes |
| `GROUP` (`G`), `-GROUP` (`-G`), `UNGROUP`, `GROUPEDIT` | named groups | Create/Add/Remove/Explode/REName/Selectable/Order | yes |
| `UNDO`, `REDO`, `MREDO` | undo / redo | number, BEgin/End, Mark/Back, Auto, Control | yes |
| `MOCORO` (Express) | move/copy/rotate/scale chain | M/C/R/S/B/U/X | yes |

> Alias trap: `CH`, `MO`, `PR`, `PROPS` open the **Properties palette**; `CHANGE` is `-CH` or its full name.

## 2. Selection basics

* `PICKFIRST=1` → noun-verb. `PICKADD=2`: picks add, Shift+pick removes. `PICKSTYLE=1` selects groups as one object — set `PICKSTYLE 0` in scripts.
* Selection keywords (console prompt text): `Window`, `Last` (`L`), `Crossing` (`C`), `BOX`, `ALL`, `Fence`, `WPolygon`, `CPolygon`, `Group`, `Add`, `Remove`, `Multiple`, `Previous`, `Undo`, `SIngle`. `L` = last-created entity — the standard scripted pick in the core console (no cursor).
* Unattended runs: `OSMODE 0`, `DYNMODE 0`, `CMDECHO 0`, `FILEDIA 0`, `CMDDIA 0`, `PICKSTYLE 0`.
* Core console quirk: `vl-cmdf` keeps sending arguments only while the command is active — an early exit (`FILLET _R 20`) or a wait at a prompt (`MEASUREGEOM`, `TIME`, `HATCHEDIT`) corrupts or hangs the script. Probe each sequence and end with the required Enter / `_X` / `_N`. `(getcname "NAME")` returns nil for some commands that still run (ALIGN, BREAKATPOINT).

## 3. MOVE and COPY

**MOVE** **(verified)**
```
Command: MOVE
Select objects: <select> <Enter>
Specify base point or [Displacement] <Displacement>: 0,0
Specify second point or <use first point as displacement>: 100,0
```
`D` = displacement `dx,dy`.

**COPY** **(verified)** — single copy per call; the prompt offers `Multiple` and `Array`.
```
Select objects: <select> <Enter>
Specify base point or [Displacement/Multiple] <Displacement>: 100,0
Specify second point or [Array] <use first point as displacement>: 120,0
```
* **Multiple**: type `M` at the base-point prompt; the second-point prompt then repeats until Enter.
* **Array** **(verified)**:
```
Specify second point or [Array] <use first point as displacement>: _A
Enter number of items to array: 3
Specify second point or [Fit]: 160,0
```
  Items are spaced base point → second point; `Fit` sets the total span.

## 4. ROTATE, SCALE, MIRROR, ALIGN

**ROTATE** **(verified)**
```
Command: ROTATE
Current positive angle in UCS:  ANGDIR=counterclockwise  ANGBASE=0
Select objects: <select> <Enter>
Specify base point: 100,0
Specify rotation angle or [Copy/Reference] <0>: 45
```
`C` rotates a copy. `R` — **Reference** **(verified)**: `Specify the reference angle <0>:` → `Specify the new angle or [Points] <0>:` (`P` picks two points). Direction follows `ANGDIR` (0 = CCW) and `ANGBASE`.

**SCALE** **(verified)**
```
Select objects: <select> <Enter>
Specify base point: 100,0
Specify scale factor or [Copy/Reference]: _R
Specify reference length <1.0000>: 40
Specify new length or [Points] <1.0000>: 20
```
`C` scales a copy. Reference mode turns a 40-unit object into 20 units without arithmetic. SCALE multiplies lengths, dim/text heights and hatch scales; text only → `SCALETEXT`.

**MIRROR** **(verified)**
```
Select objects: <select> <Enter>
Specify first point of mirror line: 0,0
Specify second point of mirror line: 0,500
Erase source objects? [Yes/No] <N>: _N
```
`_Y` erases the source. `MIRRTEXT` (default 0) keeps text readable, 1 mirrors it; `MIRRHATCH` for hatch. 3D: `MIRROR3D`.

**ALIGN** **(verified execution)**
```
Command: ALIGN
Select objects: <select> <Enter>
Specify first source point: 0,1100
Specify first destination point: 100,1100
Specify second source point: 20,1100
Specify second destination point: 120,1100
Specify third source point or <continue>: <Enter>
Scale objects based on alignment points? [Yes/No] <N>: _N
```
**No** `N` keyword exists at the third-source prompt — press Enter there, then answer the scale question. Two pairs → move + rotate; three pairs → also scale if Yes.

## 5. OFFSET

**Verified**
```
Command: OFFSET
Current settings: Erase source=No  Layer=Source  OFFSETGAPTYPE=0
Specify offset distance or [Through/Erase/Layer] <Through>: 10
Select object to offset or [Exit/Undo] <Exit>: <object>
Specify point on side to offset or [Exit/Multiple/Undo] <Exit>: 300,0
Select object to offset or [Exit/Undo] <Exit>: <Enter>
```
* `<Through>` is the default because `OFFSETDIST=-1`; after one offset the last distance becomes the default. `T` → `Specify through point or [Exit/Multiple/Undo] <Exit>:`.
* `E` (Erase) **(verified)**: `Erase source object after offsetting? [Yes/No] <No>: _Y`, then back to the distance prompt. **Gotcha:** the original is deleted, so a scripted `(entlast)` handle to it is dead (this bit our first probe).
* `L` (Layer): offsets on `Current` or `Source` layer (default `Source`). `M` (Multiple) at the side prompt **(verified)**: `Specify point on side to offset or [Exit/Undo] <next object>:` repeats until Enter.
* Works on lines, arcs, circles, ellipses, polylines (bulges kept), splines, xlines/rays. `Cannot offset that object.` when the side point is unusable (circle centre) or the distance exceeds the geometry.

## 6. Arrays — ARRAY, -ARRAY, ARRAYEDIT

`ARRAY` creates an **associative array** when `ARRAYASSOCIATIVITY=1`: editing one item updates all.

**Rectangular** **(verified)**
```
Command: ARRAY
Select objects: <select> <Enter>
Enter the type of array [Rectangular/Polar] <R>: _R
Enter the number of rows (---) <1>: 2
Enter the number of columns (|||) <1> 3
Enter the distance between rows or specify unit cell (---): 20
Specify the distance between columns (|||): 20
```
**Polar** **(verified via `-ARRAY`)**
```
Command: -ARRAY
Select objects: <select> <Enter>
Enter the type of array [Rectangular/Polar] <R>: _P
Specify center point of array or [Base]: 400,0
Enter the number of items in the array: 4
Specify the angle to fill (+=ccw, -=cw) <360>: 360
Rotate arrayed objects? [Yes/No] <Y>: _Y
```
* In this console build `ARRAY` offered only `[Rectangular/Polar]`; **path** arrays use `ARRAYPATH` (`Select objects:`; exists in the console). Path prompts, alignment and **levels** (Z copies) come from the Properties palette/ribbon.
* After a 2×3 array of one circle, `(sslength (ssget "_X"))` reported **6** entities **(observed)** — the console build materialised items as separate entities, not one array object.
* `ARRAYEDIT` (verified prompt: `Select array:`) edits an associative array (edit source / replace item); `ARRAYCLOSE` saves or discards. `ARRAYCLASSIC` → `Unknown command` in console (verified). `3DARRAY` (`3A`) is the legacy 3D array (now `ARRAY` levels); non-associative alternatives: `COPY` → Array, `MINSERT`.

## 7. TRIM and EXTEND

**TRIM** **(verified)**
```
Command: TRIM
Current settings: Projection=UCS, Edge=None, Mode=Standard
Select cutting edges ...
Select objects or [mOde] <select all>:
Select object to trim or shift-select to extend or
 [cuTting edges/Fence/Crossing/mOde/Project/Edge/eRase]:
```
* Enter at `Select objects or [mOde]` uses **all** objects as cutting edges (`<select all>`). Our probe displayed `Mode=Standard` even with `TRIMEXTENDMODE=1` — read the `Mode=` line rather than assuming the 2021+ Quick default; `mOde` switches `Quick` / `Standard`.
* Sub-options: `cuTting edges` (`T`), `Fence`, `Crossing`, `mOde` (`M`), `Project` (`P` → None/UCS/View), `Edge` (`E` → Extend/No extend), `eRase` (`R`) deletes the segment, `Undo`. Shift-select during TRIM extends. `Does not intersect with the cutting edge.` = pick segment never crosses an edge. `EDGEMODE` (0 cutting edge only, 1 extend virtually), `PROJMODE` (0 true 3D, 1 UCS, 2 view), `TRIMEDGES`, `TRIMEXTENDMODE` persist.

**EXTEND** **(verified)**
```
Command: EXTEND
Current settings: Projection=UCS, Edge=None, Mode=Standard
Select boundary edges ...
Select objects or [mOde] <select all>:
Select object to extend or shift-select to trim or
 [Boundary edges/Fence/Crossing/mOde/Project/Edge]:
```
Enter selects all boundaries, shift-select trims, `Edge=Extend` extends to the virtual intersection. `Path does not intersect with the bounding edge.` = object never reaches the boundary in the current projection. Blocks/xrefs need Express `BTRIM` / `BEXTEND` to act as edges.

## 8. FILLET, CHAMFER, BLEND

**FILLET** — setting the radius **ends the command** **(verified)**
```
Command: FILLET
Current settings: Mode = TRIM, Radius = 0.0000
Select first object or [uNdo/Polyline/Radius/Trim/mUltiple]: _R
Specify fillet radius <0.0000>: 20
Command:
```
A second `FILLET` call picks `<obj1>` at the same first prompt, then `<obj2>` at `Select second object or shift-select to apply corner or [Radius]:`.
* **Gotcha (verified):** `_R` (and CHAMFER `_D`) exits after the value — set `FILLETRAD` in LISP or call FILLET twice; the second prompt still accepts `Radius`.
* `P` (Polyline) **(verified)**: `Select 2D polyline or [Radius]:` → `1 line was filleted`. `T` trims/extends picked edges (`TRIMMODE` 1 trim, 0 keep). Radius 0 makes a sharp corner and extends/trims to meet. `mUltiple` keeps picking pairs.
* **3D**: solid edges use `FILLETEDGE` / `CHAMFEREDGE` (`FILLETRAD3D`; Loop/Chain/Radius/Edge).

**CHAMFER** **(verified)**
```
Command: CHAMFER
(TRIM mode) Current chamfer Dist1 = 0.0000, Dist2 = 0.0000
Select first line or [uNdo/Polyline/Distance/Angle/Trim/Method/mUltiple]: _D
Specify first chamfer distance <0.0000>: 15
Specify second chamfer distance <15.0000>: 15
Command:
```
A second call picks `<line1>` at the first prompt and `<line2>` at `Select second line or shift-select to apply corner or [Distance/Angle/Method]:`.
* `D` sets both distances and exits; `A` = length + angle (`CHAMMODE=1`); `M` = Method (Distance/Angle); `T` trim; `P` polyline (`Select 2D polyline or [Distance/Angle/Method]:` → `1 line was chamfered` **(verified)**); `mUltiple` repeats.

**BLEND** **(verified)**
```
Command: BLEND
Continuity = Tangent
Select first object or [CONtinuity]:
Select second object:
```
Creates a tangent (G1) or curvature (G2) SPLINE between open endpoints of two open curves (lines, arcs, open polylines, splines). `CONtinuity` toggles Tangent/Curvature.

## 9. JOIN, BREAK, BREAKATPOINT, REVERSE

**JOIN** **(verified)**
```
Command: JOIN
Select source object: <source>
Select lines to join to source: 1 found
Select lines to join to source: <Enter>
1 line joined to source
```
First pick is one object (`Select source object:`), then a selection set; the result inherits the source's layer/colour/linetype. Collinear lines → one line, otherwise polyline; concentric equal-radius arcs → arc/circle; lines+arcs+polylines → polyline; 3D polylines, splines and helices join with same-type objects. Endpoints must coincide (tiny tolerance). `PEDIT` → `Join` is the older route.

**BREAK** **(verified)**
```
Command: BREAK
Select object:
Specify first break point: 40,900
Specify second break point: 60,900
```
Passing the entity name uses the explicit two-point path; picking on the object uses the pick point as first break point (`First point` overrides). On a circle, BREAK removes the segment between the points.

**BREAKATPOINT** **(verified)** — `Select object:` → `Specify break point:`. Splits at one point with **no gap**. Not listed by `(getcname)` in the console but runs through `vl-cmdf`.

**REVERSE** **(verified)** — `Select line, polyline, spline or helix to reverse direction:` → `Select objects:` → `Object direction has been reversed.` Reverses vertex order/direction (start point, arc direction).

## 10. STRETCH and LENGTHEN

**STRETCH** **(verified prompt, crossing selection)**
```
Command: STRETCH
Select objects to stretch by crossing-window or crossing-polygon...
Select objects: _C
Specify first corner: 80,45 Specify opposite corner: 120,55
Select objects: <Enter>
Specify base point or [Displacement]: 100,50
Specify second point or <use first point as displacement>: 130,50
```
* STRETCH always wants a **crossing** window/polygon first. Objects fully inside move; vertices inside move while outside vertices stay — that stretches lines, polylines and dimensions (blocks just move). Circles, ellipses and text move without changing shape.
* Passing entity names without `_C` selects whole objects → a plain move. Script form: `(vl-cmdf "_.STRETCH" "_C" "x1,y1" "x2,y2" "" bp tp)`.

**LENGTHEN** **(verified)**
```
Command: LENGTHEN
Select an object to measure or [DElta/Percent/Total/DYnamic] <Total>: _DE
Enter delta length or [Angle] <0.0000>: 50
Select an object to change or [Undo]: 90,0
Select an object to change or [Undo]: <Enter>
```
The **pick point** decides which end changes. `DE`+`A` = delta angle for arcs; `P` percent; `T` total length; `DY` dynamic drag. Works on lines, arcs, open polylines, elliptical arcs, splines — not closed shapes; the other end stays fixed.

## 11. EXPLODE and XPLODE

**EXPLODE** **(verified)**: 2026 prompts for one object (`Select object:`).
* LWPOLYLINE → lines/arcs (width lost); blocks → components; a block reference with attributes **loses attribute values** (Express `BURST` converts them to text); dimensions, hatches, meshes, solids, regions → their parts. `EXPLMODE` (default 1) permits exploding non-uniformly scaled blocks; 0 refuses.

**XPLODE** **(verified)**
```
Command: XPLODE
Select objects to XPlode.
Select objects: <select> <Enter>
Enter an option
[All/Color/LAyer/LType/LWeight/Inherit from parent block/Explode] <Explode>:
```
Explode with control over resulting layer, colour, linetype, lineweight and depth — useful for cleaning vendor drawings in one pass. `ERASE` has no options; `OOPS` restores the last erased set.

**OVERKILL** (full AutoCAD only; `Unknown command` in the core console, verified) deletes duplicate and overlapping objects: select objects → a dialog with tolerance and ignore options (layers, colours, linetypes, combine collinear) → OK. It marks then removes duplicates — run it before counting, hatching or exporting.

## 12. PEDIT, SPLINEDIT, HATCHEDIT

**PEDIT** **(verified prompts for a converted line)**
```
Command: PEDIT
Select polyline or [Multiple]:
Object selected is not a polyline
Do you want to turn it into one? <Y> _Y
Enter an option [Close/Join/Width/Edit vertex/Fit/Spline/Decurve/Ltype gen/Reverse/Undo]:
```
* `Multiple` applies to many objects; `PEDITACCEPT=1` skips the "turn it into one?" question.
* Options: `Close`/`Open` toggle; `Join` (`Select objects:` → "n segments added to polyline", or "0 segments added" when ends don't meet) **(verified)**; `Width`; `Edit vertex` → `Next/Previous/Go/eXit` then `Break/Insert/Move/Regen/Straighten/Tangent/Width/eXit`; `Fit`; `Spline` (`SPLINETYPE`, `SPLINESEGS`); `Decurve`; `Ltype gen` (`PLINEGEN`); `Reverse`; `Undo`.
* Not for 3D solids or splines.

**SPLINEDIT** **(verified)**
```
Command: SPLINEDIT
Select spline:
Enter an option [Fit data/Close/Join/Move vertex/Refine/rEverse/convert to Polyline/Undo/eXit] <eXit>: _X
```
`Fit data` (Add/Close/Delete/Move/Purge/Tangents/Tolerance/eXit), `Close`/`Open`, `Join`, `Move vertex`, `Refine` (Add fit point/Insert knot/Add control point/Elevate order/Increase degree/Weight), `rEverse`, `convert to Polyline`, `Undo`. Spline creation in console **(verified)**: `Specify first point or [Object]:` → points → `Specify next point or [Close/Fit tolerance] <start tangent>:` → Enter → `Specify start tangent:` → `Specify end tangent:`.

**HATCHEDIT** — command-line loop in the console **(verified)**
```
Command: HATCHEDIT
Select hatch object:
Enter hatch option [DIsassociate/Style/Properties/DRaw order/ADd boundaries/Remove boundaries/recreate Boundary/ASsociate/separate Hatches/Origin/ANnotative/hatch COlor/LAyer/Transparency] <Properties>:
```
Pick an option (e.g. `P` → pattern/scale/angle) or Enter, then Enter again to leave the loop. In the GUI it opens the Hatch Editor tab; `-HATCHEDIT` is the command-line variant.

## 13. CHPROP, CHANGE, MATCHPROP, PROPERTIES

**CHPROP** **(verified)**
```
Command: CHPROP
Select objects: <select> <Enter>
Enter property to change [Color/LAyer/LType/ltScale/LWeight/Thickness/TRansparency/Material/Annotative]: _C
New color [Truecolor/COlorbook] <BYLAYER>: 1
Enter property to change [...]: _LA
Enter new layer name <0>: 0
```
`C` Color (1–255, names, `BYLAYER`, `BYBLOCK`; Truecolor/COlorbook), `LA` layer, `LT` linetype, `S` ltScale, `LW` lineweight, `T` thickness, `TR` transparency, `M` material, `A` annotative.

**CHANGE** **(verified)**
```
Command: CHANGE
Select objects: <select> <Enter>
Specify change point or [Properties]: _P
Enter property to change [Color/Elev/LAyer/LType/ltScale/LWeight/Thickness/TRansparency/Material/Annotative]: _C
New color [Truecolor/COlorbook] <1 (red)>: 3
Enter property to change [...]: <Enter>
```
A **change point** (instead of `P`) moves objects — for lines, the endpoint nearest that point; adds `Elev`. Prefer `CHPROP` for properties.

**MATCHPROP** (`MA`, `PAINTER`) — not in the core console (`Unknown command` verified). Prompts: `Select source object:` → `Select destination object(s) or [Settings]:`; `Settings` toggles which properties transfer (colour, layer, linetype, ltscale, lineweight, thickness, transparency, plot style, text/dim styles, hatch, material).

**PROPERTIES** (`CH`, `MO`, `PR`, `PROPS`) — palette only (`console=0`, not scriptable); `PROPERTIESCLOSE` (`PRCLOSE`) closes it, `QP` toggles Quick Properties. In scripts use `CHPROP`, `CHANGE` or `entmod`; palette-only settings include annotative scales, array levels and some hatch properties.

## 14. Draw order: DRAWORDER, TEXTTOFRONT, HATCHTOBACK

**DRAWORDER** **(verified)**
```
Command: DRAWORDER
Select objects: <select> <Enter>
Enter object ordering option [Above objects/Under objects/Front/Back] <Back>: _B
```
`A` above, `U` under, `F` front, `B` back (console prompt listed four; full AutoCAD docs add a Reference `R` option). `DRAWORDERCTL` (3) = order for new objects; `SORTENTS` (127) = which operations honour sort order.

**TEXTTOFRONT** **(verified)**: `Bring to front [Text/Dimensions/Leaders/All] <All>:` → `No objects found.` when nothing matches. `HATCHTOBACK` (`HB`) sends every hatch to the back.

## 15. Groups: GROUP, -GROUP, UNGROUP, GROUPEDIT

**-GROUP** **(verified)**
```
Command: -GROUP
Enter a group option
[?/Order/Add/Remove/Explode/REName/Selectable/Create] <Create>: _C
Enter a group name or [?]: G1
Enter a group description: test group
Select objects: <select> <Enter>
```
* `GROUP` (`G`) is the dialog version in full AutoCAD; `-GROUP` (`-G`) is the prompt version. Options: `?`, `Order`, `Add`, `Remove`, `Explode` (drop group, keep objects), `REName`, `Selectable`, `Create`. `UNGROUP` explodes groups; `GROUPEDIT` adds/removes members; `CLASSICGROUP` = old Group Manager.
* **Gotcha (observed):** erasing via a pick on a grouped object erased the whole group (`2 found, 1 group`). Use `PICKSTYLE 0` or entity names in scripts.

## 16. UNDO, REDO, U, MREDO, OOPS

**UNDO** **(verified)**
```
Command: UNDO
Current settings: Auto = On, Control = All, Combine = Yes, Layer = Yes
Enter the number of operations to undo or [Auto/Control/BEgin/End/Mark/Back] <1>: _BE
```
* `<n>` undoes n operations. `BEgin`/`End` bracket a group so it undoes as one; `Mark`/`Back` return to a mark; `Auto` ON/OFF; `Control` All/None/One (None disables undo — check `UNDOCTL`).
* `U` (typed at Command:) undoes one step — a built-in shortcut. `REDO` reverses the last undo, only immediately after it; `MREDO` redoes several steps.
* `OOPS` **(verified, promptless)** restores the objects of the most recent `ERASE` (and source objects removed by the last `BLOCK`); it does not undo moves.

## 17. MOCORO and grip operations

**MOCORO** (Express Tools) — one selection, chained transforms **(verified)**
```
Command: MOCORO
Select objects: <select> <Enter>
Base point: 0,0
[Move/Copy/Rotate/Scale/Base/Undo]<eXit>:
```
`M` Move, `C` Copy, `R` Rotate, `S` Scale, `B` new Base, `U` Undo, `X` exit. Operations apply to the same set and return to the prompt.

**Grips** (interactive, not scriptable): `GRIPS` 2 (0 = off), `GRIPBLOCK` 0, `GRIPSIZE` 5, `GRIPOBJLIMIT` 100 (grips suppressed above this selection size), `GRIPMULTIFUNCTIONAL` 3 (Space menu).

* Select objects → blue (cold) grips. Click one → hot; default mode `STRETCH`. **Space/Enter** cycles `STRETCH` → `MOVE` → `ROTATE` → `SCALE` → `MIRROR`; type a distance/angle or pick a point. `Esc` cancels, `EXIT` leaves grip editing. Hold **Ctrl** while moving to copy; `@` = relative displacement; Shift = ortho; the green grip menu applies the mode to a whole selection set. Scripts: use MOVE/STRETCH/ROTATE, never grips.

## 18. Gotchas and troubleshooting

| Symptom | Cause / fix |
|---|---|
| COPY made one copy and stopped | Default is single copy; use `M` (Multiple) or `A` (Array). |
| OFFSET deleted the original | `Erase source=Yes` persisted from an earlier `E` run; `E` → `N`. |
| `Does not intersect with the cutting edge.` | Pick point on a segment not crossed by an edge; `Edge` → `Extend` or `Project`. |
| STRETCH moved everything | Selection was not a crossing window; start with `_C` two corners (or `_CP`). |
| MIRROR text is backwards; EXPLODE lost attribute values | `MIRRTEXT=1` → set 0; use `BURST`/`XPLODE` for attributes. |
| OOPS restores nothing; LENGTHEN changes the wrong end | Only the last ERASE is remembered; pick near the end. Draw order may reset after rebuilds — re-apply `DRAWORDER` last. |

## 19. System variables (defaults from acadiso.dwt)

| Variable | Default | Meaning |
|---|---|---|
| `OFFSETDIST`, `OFFSETGAPTYPE` | -1.0, 0 | default distance (negative = Through); 0 extend / 1 fillet / 2 chamfer gaps |
| `FILLETRAD`, `FILLETRAD3D`, `TRIMMODE` | 0.0, 1.0, 1 | fillet radius; FILLETEDGE radius; 1 = FILLET/CHAMFER trim |
| `CHAMFERA`, `CHAMFERB`, `CHAMFERC`, `CHAMFERD`, `CHAMMODE` | 0.0, 0.0, 0.0, 0, 0 | chamfer distances / length / angle; 0 two distances, 1 length+angle |
| `EDGEMODE`, `PROJMODE`, `TRIMEDGES`, `TRIMEXTENDMODE` | 0, 1, 1, 1 | edge extension; projection 0 true 3D / 1 UCS / 2 view; 2021+ TRIM/EXTEND modes (console showed `Mode=Standard`) |
| `ARRAYASSOCIATIVITY` | 1 | new arrays associative (`ARRAYTYPE`, `ARRAYEDITSTATE` RO) |
| `COPYMODE`, `EXPLMODE`, `DELOBJ` | 0, 1, 3 | COPY repeat; explode scaled blocks; source deletion |
| `HPASSOC`, `HPISLANDDETECTION`, `HPGAPTOL`, `PLINEGEN` | 1, 1, 0.0, 0 | hatch associativity/islands/gap tolerance; linetype generation |

