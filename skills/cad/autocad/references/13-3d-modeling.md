# 13 — 3D Modeling (AutoCAD 2026)

Reference for 3D geometry in AutoCAD 2026: coordinates, UCS, solid primitives, solids from 2D, Booleans, SOLIDEDIT, slicing/sectioning, surfaces, meshes, legacy faces, drawing views, STL output, navigation. **(verified)** = run in our 2026 core-console probes (`probe/wf3.lsp`, `out/wf3.log`, `out/p3d_*.out.txt`).

## 1. Object families

| Family | DXF type | Made by | Edited by |
|---|---|---|---|
| **3D solid** | `3DSOLID` — `AcDbModelerGeometry`, `(70 . 1)`, ACIS data in `(1 . "...")` | BOX, CYLINDER, CONE, SPHERE, TORUS, WEDGE, PYRAMID, POLYSOLID, EXTRUDE, REVOLVE, LOFT, SWEEP, PRESSPULL, THICKEN, CONVTOSOLID, SURFSCULPT | UNION, SUBTRACT, INTERSECT, SOLIDEDIT, SLICE, FILLETEDGE, CHAMFEREDGE, gizmos |
| **Surface** (procedural or NURBS) | `SURFACE`, `NURBSURFACE` | PLANESURF, SURFNETWORK, SURFPATCH, SURFBLEND, SURFFILLET, SURFOFFSET, EXTRUDE/REVOLVE/LOFT/SWEEP with `MOde=Surface` | SURFTRIM/UNTRIM, SURFEXTEND, SURFSCULPT, SURFREBUILD, CV commands, CONVTONURBS |
| **Mesh** | `MESH` | MESH primitives, 3DMESH, MESHSMOOTH/CONVTOMESH | MESHREFINE, MESHSMOOTHMORE/LESS, MESHCREASE, MESHEXTRUDE, MESHCAP, MESHMERGE, MESHSPLIT, MESHCOLLAPSE, MESHSPIN |
| **Legacy faces/wireframe** | `3DFACE` (10–13 corners, 70 = invisible-edge flags); `POLYLINE` with `(70 . 8)` + `AcDb3dPolyline`; `POLYLINE`/`VERTEX` polyface; `3DMESH` | 3DFACE, 3DPOLY, PFACE, 3DMESH, RULESURF, TABSURF, EDGESURF, REVSURF | PEDIT, EDGE, EXPLODE |

- `3DSOLID`/`REGION` geometry cannot be edited via `entmod`; use modeling commands. 3D templates: `acadiso3D.dwt`, `acad3D.dwt` (`data/templates.txt`).

## 2. Setup sysvars (defaults from `data/sysvars.tsv`)

| Sysvar | Def. | Use |
|---|---|---|
| `ELEVATION` | 0 | Z for new 2D objects (per viewport, relative to UCS) |
| `THICKNESS` | 0 | Extrusion thickness for new 2D objects |
| `DELOBJ` | 3 | Source-profile handling after 3D creation: **0 keep, 1 delete**; 3 = automatic (usually deletes). Set 0 to keep profiles |
| `SOLIDCHECK` | 1 | Validate solids; keep on |
| `SOLIDHIST` / `SHOWHIST` | 0 / 1 | Keep/show part history of composite solids |
| `FACETRES` | 0.5 | Shaded/hidden tessellation 0.01–10 (raise for smooth display/STL) |
| `ISOLINES` | 4 | Wireframe isolines per curved surface (0–2047) |
| `DISPSILH` | 0 | 1 = silhouette curves only in wireframe |
| `SURFACEASSOCIATIVITY` | 1 | New surfaces stay linked to their curves |
| `SURFACEMODELINGMODE` | 0 | 0 = procedural surfaces, 1 = NURBS |
| `LOFTNORMALS` | 1 | 0 ruled, 1 smooth fit, others normal to cross sections. Also `LOFTANG1/2` 90, `LOFTMAG1/2` 0.0, `LOFTPARAM` 7 |
| `3DOSMODE` | 139 | 3D osnap bitmask (vertex, midpoint, center, node, perpendicular …) |
| `WORLDVIEW` | 1 | 1 = 3DORBIT/-VPOINT input in WCS, 0 = current UCS |

## 3. 3D coordinate entry

- Absolute `100,50,25`; relative `@50,0,25`; cylindrical `@80<30,40` (80 at 30° in XY, Z +40); spherical `@80<30<20` (80, 30° in XY, 20° above XY). A 2D point (`100,50`) lands at Z = `ELEVATION` — the usual "why is it at zero" bug.
- Point filters `.xy` / `.z` combine existing geometry; 3D object snaps (`3DOSNAP`, `3DOSMODE 139`) include `ZCEN`, `ZNEA`, `ZVER`, `PINT`, `PEDG`, `PCL`, `PPED` plus the ordinary endpoint/midpoint/center/intersection/perpendicular snaps.
- **Core console:** PLINE and CIRCLE accept **2D points only**; set `ELEVATION` for height. **(verified)** WF3: circles at `ELEVATION` 0/800 lofted into one solid.

## 4. UCS in 3D

```
Command: UCS
Current ucs name:  *WORLD*
Specify origin of UCS or [Face/NAmed/OBject/Previous/View/World/X/Y/Z/ZAxis] <World>: 0,0,0
Specify point on X-axis or <accept>: 100,0,0
Specify point on the XY plane or <accept>: 0,100,0
```
(verified — verbatim in the 2026 core console.)

| Option | Key | Behaviour |
|---|---|---|
| 3-point | (default) | origin → +X point → +XY point |
| World / Previous | `W` / `P` | WCS / pop UCS history |
| Object | `OB` | `Select object to align UCS:` — X follows the object's edge |
| View | `V` | XY parallel to screen, Z toward viewer |
| Face | `F` | click a planar solid face; best way to draw on a solid (`UCSORTHO` 1 auto-restores) |
| X / Y / Z / ZAxis | `X`,`Y`,`Z`,`ZA` | `Specify rotation angle about X axis <90>:` (`UCSAXISANG`); `ZA` = origin + point on new +Z |
| Named | `NA` | `Enter an option [Restore/Save/Delete/?]:` then `S` + `Enter name to save current UCS or [?]:` / `R` + `Enter name of UCS to restore or [?]:` |

Named (verified): `UCS` → `NA` → `S` → `TEST1` saves; `UCS` → `NA` → `R` → `TEST1` restores.

```
Command: UCSICON
Enter an option [ON/OFF/All/Noorigin/ORigin/Selectable/Properties] <ON>:
```
(verified) `UCSICON` **sysvar** default 3 (1+2): 0 off, 1 on, 2 at origin when possible. `UCSMAN` (`DDUCS`, `DDUCSP`, `UC`) manages named/orthographic/predefined UCS. Related: `UCSFOLLOW` (1 = snap to plan view on UCS change; keep 0), `UCSORTHO`, `UCSVP`, `UCSBASE`, read-only `UCSNAME`/`UCSORG`/`UCSXDIR`/`UCSYDIR`; `PLAN` (Enter = UCS plan, `W` = world).

**Draw on a face:** `UCS` → `F` → pick face → draw (`RECTANG 50,20 550,320`) → `EXTRUDE L` Enter `80` → `UCS` `W`.

## 5. ELEVATION and THICKNESS

- `ELEVATION` = Z of new objects; `THICKNESS` = extrusion along UCS Z. Legacy `ELEV` sets both (`Specify new default elevation <0.0000>:` → `Specify new default thickness <0.0000>:`); `THICKNESS` (alias `TH`) is also a command.
- Applies to LINE, PLINE, CIRCLE, ARC, ELLIPSE, TEXT, blocks, hatches, 2D SOLID. A thick circle is a hollow tube, not a solid — use EXTRUDE for cutters; `CONVTOSOLID` converts uniform-thickness objects. Both are entity properties (DXF 38/39); the `ELEVATION` sysvar is per viewport.

## 6. Solid primitives (verified prompts)

| Command | Alias | Prompts | Key options |
|---|---|---|---|
| `BOX` | — | `first corner or [Center]:` → `other corner or [Cube/Length]:` → `height or [2Point]:` | `Cube`, `Length` (L×W×H), negative height, `Center` |
| `CYLINDER` | `CYL` | `center point of base or [3P/2P/Ttr/Elliptical]:` → `base radius or [Diameter]:` → `height or [2Point/Axis endpoint] <50.0000>:` | `Elliptical`; `Axis endpoint` sets height + direction |
| `CONE` | — | `center point of base or [3P/2P/Ttr/Elliptical]:` → `base radius or [Diameter] <40.0000>:` → `height or [2Point/Axis endpoint/Top radius] <80.0000>:` | `T` at height prompt = top radius (frustum); `Axis endpoint` |
| `SPHERE` | — | `center point or [3P/2P/Ttr]:` → `radius or [Diameter]:` | |
| `TORUS` | `TOR` | `center point or [3P/2P/Ttr]:` → `radius or [Diameter] <40.0000>:` → `tube radius or [2Point/Diameter]:` | lies in UCS XY |
| `WEDGE` | `WE` | `first corner or [Center]:` → `other corner or [Cube/Length]:` → `height or [2Point]:` | base in XY, slope toward −X |
| `PYRAMID` | `PYR` | header `4 sides  Circumscribed`; `center point of base or [Edge/Sides]:` (S → `Enter number of sides <4>:`) → `base radius or [Inscribed]:` → `height or [2Point/Axis endpoint/Top radius]:` | 3–32 sides; `Edge`; `Top radius`; `Inscribed` |
| `POLYSOLID` | `PSOLID` | `Height = 80.0000, Width = 5.0000, Justification = Center`; `start point or [Object/Height/Width/Justify] <Object>:` → `next point or [Arc/Undo]:` … Enter | `Object` converts a 2D object; `Justify` Left/Right/Center. **Next-point prompts take 2D points only** — `200,600,0` → "2D point or option keyword required" (verified) |
| `HELIX` | — | `Number of turns = 3`; `center point of base:` → `base radius or [Diameter] <1.0000>:` → `top radius or [Diameter] <0.0000>:` → `helix height or [Axis endpoint/Turns/Turn height/tWist] <Auto>:` | 2D spline or 3D spring (not a solid); SWEEP a circle along it |

AutoCAD prints these as `Specify <text>`; option lists are verbatim. Verified (WF3): `BOX 0,0,0 → 1000,1000 → 500`; `CYLINDER 500,500,500 → 200 → 600`; LISP `(vl-cmdf "_.BOX" "0,0,0" "1000,1000" "500")`.

## 7. Solids from 2D: EXTRUDE, REVOLVE, LOFT, SWEEP, PRESSPULL

| Command | Alias | Verified prompt chain | Options |
|---|---|---|---|
| `EXTRUDE` | `EXT` | `Current wire frame density:  ISOLINES=4, Closed profiles creation mode = Solid` → `Select objects to extrude or [MOde]:` → `Specify height of extrusion or [Direction/Path/Taper angle/Expression]:` | `MOde` Solid/Surface; `Direction`, `Path`, `Taper angle`, `Expression`; negative height extrudes down |
| `REVOLVE` | `REV` | `Select objects to revolve or [MOde]:` → `Specify axis start point or define axis by [Object/X/Y/Z] <Object>:` → `Specify axis endpoint:` → `Specify angle of revolution or [STart angle/Reverse/EXpression] <360>:` | axis by 2 points, `Object` (line/arc/axis), or UCS `X`/`Y`/`Z`; profile must not cross the axis |
| `LOFT` | — | `Select cross sections in lofting order or [POint/Join multiple edges/MOde]:` → `2 cross sections selected` → `Enter an option [Guides/Path/Cross sections only/Settings] <Cross sections only>:` | `POint` start/end point; `Join multiple edges`; `MOde`; `Settings` (Ruled/Smooth Fit/Draft/Close). Cross-section order matters |
| `SWEEP` | — | `Select objects to sweep or [MOde]:` → `Select sweep path or [Alignment/Base point/Scale/Twist]:` | `Scale`, `Twist` (degrees), `Alignment` (profile stays perpendicular or not) |
| `PRESSPULL` | — | `Select object or bounded area or [Multiple]:` then `Specify extrusion height or ...` | Pushes/pulls a bounded area or solid face. **(verified)** core console accepts only a **2D point** and rejects a 3D face pick; script with EXTRUDE instead |

```
Command: LOFT
Select cross sections in lofting order or [POint/Join multiple edges/MOde]: ALL
 2 cross sections selected
Enter an option [Guides/Path/Cross sections only/Settings] <Cross sections only>:
```
(verified in the 2026 core console; `ALL` stood in for a selection set — `""` after the set does the same. EXTRUDE verified: `Select objects to extrude or [MOde]: L` → `Specify height of extrusion or [Direction/Path/Taper angle/Expression]: 300`.)

- Profiles must be closed, planar, non-self-intersecting and in the current UCS; `PEDIT` → `Close` fixes gaps. `Select objects: L` picks the last entity and works in the console.
- `LOFT` needs 2+ sections; `LOFTNORMALS 0` gives a ruled loft, `S Settings` exposes draft angles/close surface; open sections or `MOde=Surface` produce a `SURFACE`.
- `DELOBJ 1` in WF3 consumed every profile (final DWG contained solids only). For reusable skeletons set `DELOBJ 0`.
- Sweep paths: line, polyline, arc, spline, helix, ellipse; at sharp corners the profile can self-intersect — use `Base point`/`Alignment`.

## 8. Booleans

| Command | Alias | Prompts | Result |
|---|---|---|---|
| `UNION` | `UNI` | `Select objects:` … Enter | One combined solid/region/surface |
| `SUBTRACT` | `SU` | `Select objects:` (targets) Enter → `Select objects:` (cutters) Enter | Target minus cutters |
| `INTERSECT` | `IN` | `Select objects:` (2+) Enter | Common volume only |

- **SUBTRACT order:** first selection survives, second is removed. **(verified)** WF3 `(vl-cmdf "_.SUBTRACT" ss1 "" ss2 "")` (box set minus cylinder set).
- Operands must be the same family (convert first: CONVTOSOLID, THICKEN). Disjoint solids union into one multi-lump solid — SOLIDEDIT Body `seParate solids` splits them. Empty result = no overlap or a bad solid: run SOLIDEDIT Body `Check`. Closed 2D regions can be Boolean-ed too.

## 9. SOLIDEDIT, FILLETEDGE, CHAMFEREDGE, XEDGES

**Verified 2026 prompt tree (core console):**
```
Command: SOLIDEDIT
Solids editing automatic checking:  SOLIDCHECK=1
Enter a solids editing option [Face/Edge/Body/Undo/eXit] <eXit>: F
Enter a face editing option
[Extrude/Move/Rotate/Offset/Taper/Delete/Copy/coLor/mAterial/Undo/eXit] <eXit>: X
Enter a solids editing option [Face/Edge/Body/Undo/eXit] <eXit>: E
Enter an edge editing option [Copy/coLor/Undo/eXit] <eXit>: X
Enter a solids editing option [Face/Edge/Body/Undo/eXit] <eXit>: B
Enter a body editing option
[Imprint/seParate solids/Shell/cLean/Check/Undo/eXit] <eXit>: X
```
**2026 change:** the top level lists only `[Face/Edge/Body/Undo/eXit]`; old `From/Material/History/Color` top options are gone (use Properties, MATERIALS, `SOLIDHIST`).

| Level | Option | Effect |
|---|---|---|
| Face | `Extrude` | Extrude picked planar face (Enter = whole solid) |
| Face | `Move`, `Rotate`, `Offset`, `Taper` | Move along normal; rotate about axis; offset parallel; taper to a point |
| Face | `Delete`, `Copy`, `coLor`, `mAterial` | Remove face; copy face as region/surface; face colour; face material |
| Edge | `Copy`, `coLor` | Copy edge (line/arc/spline/circle); colour edge |
| Body | `Imprint` | Emboss 2D geometry on a face (creates edges to extrude) |
| Body | `seParate solids` | Split disjoint lumps into separate solids |
| Body | `Shell` | Solid → select solid → `Remove faces or [Undo/Add/ALL]:` pick faces Enter → `Enter the shell offset distance:` |
| Body | `cLean` | Merge redundant faces/edges (Boolean cleanup) |
| Body | `Check` | ACIS validity check — there is **no standalone `CHECK` command** in 2026 |

| Command | Verified prompt | Use |
|---|---|---|
| `FILLETEDGE` | `Radius = 1.0000` → `Select an edge or [Chain/Loop/Radius]:`; `R` → `Enter fillet radius or [Expression] <1.0000>:` | Constant-radius edge fillet; `Chain`, `Loop` |
| `CHAMFEREDGE` | `Distance1 = 1.0000, Distance2 = 1.0000` → `Select an edge or [Loop/Distance]:`; `D` → `Specify Distance1 or [Expression] <1.0000>:` → `Specify Distance2 …` | Edge bevel; `Loop` |
| `CONVTOSOLID` / `CONVTOSURFACE` | `Select objects:` | Mesh or uniform-thickness object → faceted solid / surface |

- Also: `XEDGES` (`Select objects:` → Enter); `OFFSETEDGE` (`Select one planar face or [Loop/ouTput/Undo]:`); `IMPRINT` (`Select a 3D solid or surface:` → `Select an object to imprint:` → `Delete the source object [Yes/No] <N>:`).
- **Verified limitation:** FILLETEDGE/CHAMFEREDGE need a picked edge; `L`/"Last" gave "No edges to chamfer" / "0 edge(s) selected for fillet". SOLIDEDIT face/edge branches are pick-driven too — do them in the GUI; headless scripts can only reach option prompts.

## 10. Move, rotate, align, slice, section, measure

| Command | Alias | Notes |
|---|---|---|
| `3DMOVE` / `3DROTATE` / `3DSCALE` | `3M` / `3R` / `3S` | Gizmos: move (pick base point, click an axis arrow and type the distance; `Displacement` option for coordinates); rotate (click X/Y/Z ring, `Specify angle of rotation:`); scale |
| `3DALIGN` / `ALIGN` / `3DARRAY` | `3AL` / `AL` / `3A` | `3DALIGN`: up to 3 source→destination point pairs (3 pairs = full orientation); `ALIGN`: 2D/3D point pairs with optional scale; `3DARRAY`: 3D rectangular/polar. **GUI only** |
| `MIRROR3D` | `3DMIRROR` | Plane by 3 points, `Object`, `Last`, `Zaxis`, `View`, `XY`, `YZ`, `ZX` (see prompt below) |
| `ROTATE3D` | — | Axis by `Object/Last/View/Xaxis/Yaxis/Zaxis/2points` then angle. GUI only (`console=0`) |
| `SLICE` | `SL` | Cut with a plane or surface; keep one side or `B` both |
| `SECTION` | `SEC` | Creates a **REGION** where the plane meets the solids; the solid is unchanged |
| `SECTIONPLANE` | `SPLANE` | Live section object; `LIVESECTION`, `SECTIONPLANEJOG`, `SECTIONPLANESETTINGS`, `SECTIONPLANETOBLOCK` (`GENERATESECTION`). GUI |
| `INTERFERE` | `INF` | Overlap check between two selections: temporary interference solid + volume report (`INTERFERECOLOR`, `INTERFEREOBJVS`, `INTERFEREVPVS`). GUI only |
| `MASSPROP` | — | `Select objects:` → volume, mass, bbox, centroid, inertias, radii, principal moments → `Write analysis to a file? [Yes/No] <N>:` |

```
Command: SLICE
Select objects to slice: L
Select objects to slice:
Specify start point of slicing plane or [planar Object/Surface/Zaxis/View/XY/YZ/ZX/3points] <3points>: XY
Specify a point on the XY-plane <0,0,0>: 0,0,25
Specify a point on desired side or [keep Both sides] <Both>: B
```
`SECTION` (verified) asks the same way: `Select objects:` → `Specify first point on Section plane by [Object/Zaxis/View/XY/YZ/ZX/3points] <3points>:` → `Specify a point on the XY-plane <0,0,0>:`. `MIRROR3D` (verified): `Select objects:` → `Specify first point of mirror plane (3 points) or [Object/Last/Zaxis/View/XY/YZ/ZX/3points] <3points>:` (e.g. `XY`) → `Specify point on XY plane <0,0,0>:` → `Delete source objects? [Yes/No] <N>:`

- **SLICE both sides** — WF3: `(vl-cmdf "_.SLICE" ss1 "" "_XY" "0,0,300" "_B")`. `_B` keeps both halves; omit it and pick the kept side.
- **MASSPROP** in WF3 (5 solids): Volume `814559716.9735` mm³; bbox `X 0.0000–7300.0000`, `Y -100.0000–1000.0000`, `Z -300.0000–800.0000`; centroid `(1860.7494, 438.8734, 224.2549)`. The console pages the report with `Press ENTER to continue:` (CMDECHO 0 printed it straight through); pass `"_N"` after the selection to skip the `.mpr` file.
- `SECTION` regions sit on the cut plane — move them clear before hatching. For layout section views use `SECTIONPLANE` → `SECTIONPLANETOBLOCK`. `MIRROR3D` with `<N>` adds a mirrored copy; `Y` mirrors in place.

## 11. Surfaces

Procedural surfaces (`SURFACEMODELINGMODE 0`) keep history; NURBS surfaces (`1`, or `CONVTONURBS`) expose CVs. Surfaces are zero-thickness; `THICKEN` makes solids.

| Command | Alias | Purpose / notable prompts |
|---|---|---|
| `PLANESURF` | — | `first corner or [Object] <Object>:` → `other corner:`; `Object` converts a closed 2D object |
| `SURFNETWORK` | `NETWORKSRF` | `Select curves in first direction:` Enter → `Select curves in second direction:` Enter |
| `SURFPATCH` | `PATCH` | `Select edges or [Chain/Tolerance]:` — caps/patches an open edge loop |
| `SURFBLEND` / `SURFFILLET` | `BLENDSRF` / `FILLETSRF` | `Select first surface edge:` → `Select second surface edge:` / `Select first surface:` → `Select second surface:` → `Specify fillet radius or [Expression]:` |
| `SURFOFFSET` / `SURFEXTEND` | `OFFSETSRF` / `EXTENDSRF` | `Select surface to offset:` → side → `Specify offset distance:` / `Select surface edges:` Enter → `Select object to extend to or [Mode]:` |
| `SURFTRIM` / `SURFUNTRIM` | — | Trim one surface against another / restore trimmed areas |
| `SURFREBUILD` | — | Rebuild NURBS surface to simplify CVs (dialog; not in console) |
| `SURFSCULPT` | `CREATESOLID` | `Select surfaces or solids to sculpt:` — trims + unions a closed set into a watertight 3D solid |
| `THICKEN` | — | `Select surfaces to thicken:` → `Specify thickness:` → solid |
| `CONVTOSURFACE` / `CONVTOSOLID` | — | Mesh or thickness object → faceted surface / solid |
| `CONVTONURBS` | — | Surface/solid/mesh → editable NURBS surface |

**Name traps:** no `SURFLOFT`, `SURFEXTRUDE`, `SURFREVOLVE` — use `LOFT`/`EXTRUDE`/`REVOLVE` with `MOde` → `Surface`. `SURFSCULPT` (`CREATESOLID`) is the only patch-to-solid tool.

- Extras: `SURFEXTRACTCURVE`, `PROJECTGEOMETRY`; CV editing `CVSHOW` (POINTON), `CVHIDE`, `CVADD`, `CVREMOVE`, `CVREBUILD`, `3DEDITBAR` (after `CONVTONURBS`); `SURFACEASSOCIATIVITY` toggle.
- Analysis: `SURFACEANALYSIS`, `ANALYSISCURVATURE`, `ANALYSISDRAFT`, `ANALYSISZEBRA` (aliases `CURVATUREANALYSIS`, `ZEBRA`); sysvars `VSACURVATURE*`, `VSADRAFTANGLE*`, `VSAZEBRA*`.
- `SURFSCULPT` fails on gaps (all boundary edges must coincide); run SOLIDEDIT Body → `Check` afterwards. `THICKEN` on tight curvature self-intersects.

## 12. Meshes

| Command | Alias | Purpose |
|---|---|---|
| `MESH`, `MESHPRIMITIVEOPTIONS`, `MESHOPTIONS` | — | Mesh primitives (box, cone, cylinder, pyramid, sphere, wedge, torus) and tessellation dialogs — GUI only |
| `3DMESH` | — | `Enter number of vertices in M direction:` / `in N direction:` then each `Vertex (m,n):` (console=1) |
| `MESHSMOOTH` / `CONVTOMESH` | `SMOOTH` | Convert 3D solids, surfaces, regions, closed polylines to mesh objects |
| `MESHREFINE` | `REFINE` | Subdivide selected mesh faces without changing shape |
| `MESHSMOOTHMORE` / `MESHSMOOTHLESS`, `MESHCREASE` / `MESHUNCREASE` | `MORE` / `LESS`, `CREASE` / `UNCREASE` | Smoothness level up/down; crease/remove crease on faces, edges, vertices |
| `MESHEXTRUDE`, `MESHMERGE`, `MESHSPLIT` (`SPLIT`) | — | Extrude a mesh face; merge adjacent faces; split a face |
| `MESHCOLLAPSE`, `MESHSPIN`, `MESHCAP` | — | Merge vertices; spin a shared edge; cap open edges |
| `SMOOTHMESHCONVERT` | — | Mesh → smooth or faceted form (also sysvar, default 0) |

Sysvars: `SMOOTHMESHCONVERT 0`, `SMOOTHMESHGRID 3`, `SMOOTHMESHMAXLEV 4`, `SMOOTHMESHMAXFACE 1000000`, `MESHTYPE 1` (1 = mesh object, 0 = legacy polyface), `DIVMESHBOX*/CYL*/CONE*/SPHERE*/TORUS*/PYR*/WEDGE*`, `FACETER*`.

**Console reality:** `MESH` and all MESH editing commands have `console=0`; only `3DMESH`, `PFACE`, `3DFACE`, `RULESURF`, `TABSURF`, `EDGESURF`, `REVSURF` work headless. Meshes are face shells — no Booleans, no SOLIDEDIT; convert with `CONVTOSOLID` (faceted) or `CONVTONURBS`; solid→mesh→solid loses analytic surfaces. `STLOUT` accepts watertight meshes.

## 13. Legacy faces and mesh surfaces

| Command | Alias | Prompts (all start with "Specify"; 3DFACE/3DPOLY verified verbatim, others standard) |
|---|---|---|
| `3DFACE` | `3F` | `first point or [Invisible]:` → `second point or [Invisible]:` → `third point or [Invisible] <exit>:` → `fourth point or [Invisible] <create three-sided face>:` → `third point or [Invisible] <exit>:` — 3/4-sided patch; `Invisible` hides the next edge; chains while picking |
| `3DPOLY` | `3P` | `start point of polyline:` → `endpoint of line or [Undo]:` → `endpoint of line or [Close/Undo]:` — non-planar polyline |
| `PFACE` | — | `location for vertex 1:` … Enter → `Face 1, vertex 1:` … (polyface mesh by index) |
| `RULESURF` / `TABSURF` | — | `Select first defining curve:` → `Select second defining curve:` / `Select object for path curve:` → `Select direction vector:` |
| `EDGESURF` / `REVSURF` | — | `Select edge 1:` … `Select edge 4:` / `Select object to revolve or [Object]:` → `Select object that defines the axis of revolution:` → `Specify start angle <0>:` → `Specify included angle (+=ccw, -=cw) <360>:` |
| `EDGE` | — | `Select edge of 3D face or [Display/Date]:` — toggle visibility of a 3DFACE edge |

- Not solids: no Booleans, no mass properties. Density comes from `SURFTAB1` (RULESURF/TABSURF) and `SURFTAB2` (REVSURF/EDGESURF), default 6 → use 24–48 for smooth output; convert with `CONVTOSOLID`/`CONVTONURBS` or rebuild with surface tools.

## 14. 2D drawing views from 3D

**Modern drawing views** (associative, layout-based, GUI only; `console=0`):

| Command | Effect |
|---|---|
| `VIEWBASE` | Base view of the model on the current layout: pick model source, orientation, scale, placement |
| `VIEWPROJ` | Projected orthographic/iso view from an existing base view (pick direction) |
| `VIEWSECTION` | Section view cut through an existing view (cut line, depth, label) |
| `VIEWDETAIL` | Enlarged detail view of a region of a view |
| `VIEWEDIT` | Edit view scale, orientation, label, hidden-line display, style |
| `VIEWUPDATE` | Refresh views after the model changed (`VIEWUPDATEAUTO` 1 = automatic) |

Workflow: model in model space → layout (`TILEMODE 0`) → `VIEWBASE` ("From Model Space", orientation, scale) → `VIEWPROJ`/`VIEWSECTION`/`VIEWDETAIL` → `VIEWEDIT` for scale/hidden lines. Styles: `CVIEWDETAILSTYLE`/`CVIEWSECTIONSTYLE` (e.g. `Imperial24`).

**Legacy / snapshot tools** (GUI only): `FLATSHOT` (`FSHOT`) projects all 3D objects onto the current view plane as a 2D block (options: current/new block, hidden lines, foreground lines, tangential edges); `SOLVIEW` makes orthographic views + layers (`view-VIS/-HID/-DIM/-SEC`) + layout viewports; `SOLDRAW` draws profiles/sections in those viewports; `SOLPROF` makes 2D profile images in a floating viewport (`-PV`, `-PH` layers). None update with the model.

**Console-compatible substitutes:** `SECTION` (region on the cut plane), `XEDGES` (wireframe edges), `-PLOT` of a Hidden-style view, `DXFOUT`. `FLATTEN` (Express Tools) is GUI-only.

## 15. Export and 3D printing

| Command | Alias | Purpose |
|---|---|---|
| `STLOUT` | — | One watertight solid/mesh → ASCII or binary STL |
| `ACISOUT` / `ACISIN` | — | Export/import exact ACIS `.sat` bodies |
| `3DDWF`, `EXPORTDWF` (`EDWF`), `EXPORTDWFX` | — | 3D DWF/DWFx publish (`3DDWFPREC` 0–6 tessellation) |
| `3DPRINT` / `3DPRINTSERVICE` | `3DP`, `3DPLOT`, `RAPIDPROTOTYPE` | Send solids/watertight meshes to Autodesk Print Studio (legacy) or an online 3D print service — GUI only |

**STLOUT — verified end to end in the core console:**
```
Command: STLOUT
Select solids or watertight meshes: L
Create a binary STL file? [Yes/No] <Y>: N
Enter STL file name <C:\Users\...\Documents\acadiso.stl>: C:/ProgramData/hermes/autocad/out/p3d.stl
```
It wrote a 3,431-byte ASCII STL starting `solid AutoCAD` (100×100×50 box). In LISP: `(vl-cmdf "_.STLOUT" (entlast) "" "_N" "C:/out/part.stl")` — `_N` = ASCII, `_Y` = binary.
- STL numbers are **drawing units** (mm on acadiso templates). One solid per call — UNION first; invalid candidates are filtered ("1 was filtered out" observed). Confirm with SOLIDEDIT Body `Check`; raise `FACETRES` for smooth curves.

## 16. 3D navigation

| Command | Alias | What it does |
|---|---|---|
| `VPOINT` / `-VPOINT` | `VP`, `DDVPOINT` | `Specify a view point or [Rotate] <0,0,1>: 1,-1,1` (`Rotate` = angle from X, angle from XY); `-VPOINT` verified in WF3 |
| `PLAN` / `ZOOM` | `Z` | Plan view (current/world/named UCS); `E` extents (verified), `W`, `P`, `O`, `C`, `S`, `XP` |
| `3DORBIT` / `3DFORBIT` / `3DCORBIT` | `3DO`, `ORBIT` | Constrained orbit (no roll) / free orbit with roll / continuous orbit |
| `3DPAN`, `3DZOOM`, `3DSWIVEL`, `3DDISTANCE`, `3DCLIP` | — | Pan, zoom, swivel, dolly, clipping planes during orbit |
| `3DWALK` / `3DFLY` | `3DNAVIGATE`, `3DW` | First-person walk / free flight; `WALKFLYSETTINGS` sets speed, step, FPS (console=1) |
| `VPORTS` | `VIEWPORTS`, `-VPORTS` | Viewport layouts (`-VPORTS` accepts `4`; `CVPORT` picks the viewport); legacy `DVIEW` (`DV`) still exists |
| `PERSPECTIVE` | — | **Sysvar** (not a command): 1 = perspective; `LENSLENGTH` 50 mm; `VIEWDIR`/`TARGET`/`VIEWSIZE` read-only |
| `CAMERA` / `NAVVCUBE` | `CAM` / `CUBE` | Camera object (file 14); ViewCube (`NAVVCUBEDISPLAY 3`, `NAVVCUBEOPACITY 50`, `DISPLAYVIEWCUBEIN2D/3D` ON) |
| `NAVSWHEEL`, `NAVBAR`, `NAVSMOTION` | `WHEEL`, `MOTION` | SteeringWheels; NavBar (`NAVBARDISPLAY 1`); ShowMotion shots |
| `VIEW` / `-VIEW` / `NEWVIEW` | `V`, `-V`, `NVIEW` | Named views (camera/UCS/visual style); `-VIEW` is console-capable. `3DOSNAP` sets 3D osnaps (`3DOSMODE 139`); `ORBITAUTOTARGET` 1 = pivot on a model point |
| `VISUALSTYLES` / `VSCURRENT` | `VSM` / `VS` | Visual style manager / set style (file 14) |

- **No `NAVIGATE` command exists** — the navigation palettes are `NAVVCUBE`, `NAVSWHEEL`, `NAVSMOTION`, `NAVBAR`.
- **Console:** orbits/walk/pan/zoom are interactive; only `-VPOINT`, `ZOOM`, `PLAN`, `-VIEW`, `PERSPECTIVE`, `LENSLENGTH` are scriptable. Set the view direction before `PERSPECTIVE 1`.

## 17. Verified workflow WF3 (core console, 2026)

`probe/wf3.lsp` → `out/wf3.log` / `out/wf3.out.txt`:

| Step | Command input | Log |
|---|---|---|
| 1–3 | `BOX 0,0,0 1000,1000 500`; `CYLINDER 500,500,500 200 600`; `SUBTRACT` box set ← cylinder set | all OK |
| 4 | closed `PLINE` L-shape `2000,0 … 2000,1000 C` → `EXTRUDE` 300 | OK |
| 5 | `CIRCLE 4000,500 300` @ `ELEVATION 0`; `CIRCLE 4000,500 150` @ `ELEVATION 800`; `LOFT` both | OK ("2 cross sections selected") |
| 6–7 | `LINE 5200,0 6000,0` + `CIRCLE 5200,0 100` → `SWEEP` circle along line; closed `PLINE 7000,0 … 7000,400 C` → `REVOLVE` axis `(7000,0)`–`(7000,1000)` 360° | OK |
| 8–9 | `SLICE` solid `_XY 0,0,300 _B` (split, both kept); `-VPOINT 1,-1,1`; `ZOOM _E`; `MASSPROP`; `SAVEAS 2018 out/wf3.dwg` | OK |

Result: `DWGNAME=wf3.dwg`, **5 3DSOLIDs, 6 entities total**; MASSPROP volume `814559716.9735`, bbox `X 0–7300`, `Y -100–1000`, `Z -300–800`; centroid `(1860.7494, 438.8734, 224.2549)`.

```lisp
(vl-cmdf "_.BOX" "0,0,0" "1000,1000" "500")         (setq ss1 (ssadd (entlast)))
(vl-cmdf "_.CYLINDER" "500,500,500" "200" "600")    (setq ss2 (ssadd (entlast)))
(vl-cmdf "_.SUBTRACT" ss1 "" ss2 "")                ; "" ends each selection prompt
(vl-cmdf "_.EXTRUDE" (entlast) "" "300")            ; (entlast) = last entity
```
Pattern: entity name for a single object, selection set + `""` for `Select objects:` prompts. Full script: `probe/wf3.lsp`.

## 18. Gotchas

| Symptom | Cause | Fix |
|---|---|---|
| Geometry at Z=0 | 2D point typed; `ELEVATION` 0 | type `x,y,z` or set `ELEVATION` |
| EXTRUDE/REVOLVE fails | open/self-intersecting/non-planar profile, or profile on the axis | PEDIT `Close`; check `LIST`; redraw in UCS |
| Profile disappears | `DELOBJ` 1 or 3 | undo, `DELOBJ 0`, redo |
| Boolean empty | wrong SUBTRACT order or no overlap | targets first, cutters second; test with INTERFERE |
| "Invalid option keyword" in a `.scr` | earlier prompt ate a line (each line = one Enter; blank line at Command: repeats last command) | feed every prompt explicitly |
| VIEWBASE/FLATSHOT/SOLVIEW unknown in console | GUI-only (`console=0`) | GUI, or SECTION + XEDGES |
| `SURFLOFT`/`CHECK`/`PERSPECTIVE` unknown | not commands | LOFT `MOde Surface`; SOLIDEDIT `Body Check`; `(setvar "PERSPECTIVE" 1)` |
