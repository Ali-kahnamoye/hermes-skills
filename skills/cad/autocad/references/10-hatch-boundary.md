# Hatch, gradients, boundaries, regions, wipeout, revision clouds

Covers `HATCH`/`-HATCH`, `HATCHEDIT`, `GRADIENT`, `BOUNDARY`/`-BOUNDARY`, `REGION`, `WIPEOUT`, `REVCLOUD`,
`HATCHGENERATEBOUNDARY`, `HATCHSETBOUNDARY`, `HATCHSETORIGIN`, `HATCHTOBACK`, `SUPERHATCH` and all `HP*` sysvars.

## 1. HATCH — filling areas

**Command-line sequence (verified in AutoCAD 2026 core console, `-HATCH`):**

```
Command: -HATCH
Current hatch pattern:  ANSI31
Specify internal point or [Properties/Select objects/draW boundary/remove Boundaries/Advanced/DRaw order/Origin/ANnotative/hatch COlor/LAyer/Transparency]: P
Enter a pattern name or [?/Solid/User defined/Gradient] <ANGLE>: ANSI31
Specify a scale for the pattern <1.0000>: 40
Specify an angle for the pattern <0>: 0
... (back to the main prompt)
... S    (Select objects)
Select objects: <pick a closed object or pass an entity name / selection set in LISP>
Select objects: <Enter>
... <Enter> again to finish
```

- Choose a pattern first (`P` → name, scale, angle), or pick an internal point (needs an on-screen pick → GUI only),
  or `S` to hatch from selected closed objects.
- `ANSI31` scale 40 with a 200 mm wall on a 1:1 mm drawing reads well; in imperial drawings (`acad.pat`) the same
  pattern is 1/8" spacing, so use small scales (0.5–5).
- The hatch becomes **associative** (`HPASSOC 1`) when the boundary is a closed object and `HPASSOC` is on.
- Solid fill: pattern `SOLID` (or `_S` in Properties).

### Interactive HATCH (ribbon / dialog)

`HATCH` (alias `H`, `BH`) opens the Hatch Creation contextual ribbon tab: Pattern list, Scale, Angle, Origin,
Boundary (Pick points / Select / Remove), Islands, Associativity, Annotative, Properties, Layer, Transparency.
Set `HPDLGMODE 1` to force the old modal dialog, `HPDLGMODE 2` = ribbon (default), `HPDLGMODE 0` = no dialog.

### `-HATCH` options (command line)

`Properties` (pattern/scale/angle or U user-defined: spacing `HPSPACE`, double `HPDOUBLE`, angle; or Gradient),
`Select objects`, `draW boundary` (pick an internal point and draw a new boundary), `remove Boundaries`,
`Advanced` (island detection, boundary set, gap tolerance…), `DRaw order` (none/back/front), `Origin`,
`ANnotative`, `hatch COlor`, `LAyer`, `Transparency`.

### HATCHEDIT / boundary tools

| Command | What it does |
|---|---|
| `HATCHEDIT` (`HE`) | Edit pattern/scale/angle/origin/boundaries/associativity/area; GUI dialog; `-HATCHEDIT` is the command-line variant |
| `HATCHGENERATEBOUNDARY` | Creates a new boundary object (polyline/region) tracing the hatch boundary |
| `HATCHSETBOUNDARY` | Replaces the hatch boundary with a selected object |
| `HATCHSETORIGIN` | Changes the hatch origin (for pattern alignment) |
| `HATCHTOBACK` (`HB`) | Sends all hatches behind every other object (draw order) |
| `SUPERHATCH` (Express) | Uses an image/block/xref/wipeout as a hatch pattern |
| `EXPLODE` on hatch | Explodes to lines/points (loses associativity) — last resort |

### Hatch sysvars (all from `data/sysvars.tsv`)

| Sysvar | Default | Meaning |
|---|---|---|
| `HPNAME` | `"ANSI31"` | default pattern name |
| `HPSCALE` | `1` | default pattern scale |
| `HPANG` | `0` | default pattern angle (degrees) |
| `HPSPACE` | `1` | spacing of user-defined patterns |
| `HPDOUBLE` | `0` | double the lines of user-defined patterns |
| `HPASSOC` | `1` | create associative hatches |
| `HPISLANDDETECTION` | `1` | island detection on |
| `HPISLANDDETECTIONMODE` | `1` | 0 normal, 1 outer, 2 ignore |
| `HPGAPTOL` | `0` | gap tolerance (close small gaps in boundaries) |
| `HPBOUND` | `1` | BOUNDARY output: 0 = region, 1 = polyline |
| `HPBOUNDRETAIN` | `0` | retain boundary objects (from dialog) |
| `HPLAYER` | "use current" | layer for new hatches |
| `HPCOLOR` | "use current" | colour for new hatches |
| `HPTRANSPARENCY` | "use current" | transparency |
| `HPANNOTATIVE` | `0` | annotative hatch creation |
| `HPORIGIN` / `HPORIGINMODE` | `0,0` / `0` | hatch origin (mode 0 = local, 1 = global…) |
| `HPDRAWORDER` | `3` | draw order mode for new hatches |
| `HPDRAWMODE` | `Area` | draw mode |
| `HPSEPARATE` | `0` | create separate hatches for separate boundaries |
| `HPPICKMODE` | `0` | pick-point mode |
| `HPQUICKPREVIEW` / `HPQUICKPREVTIMEOUT` | ON / 2 | quick preview |
| `HPMAXAREAS` / `HPMAXLINES` / `HPMAXLOOPS` | 100 / 100000 / 1000 | limits |
| `HPOBJWARNING` | 100000 | object-count warning threshold |
| `HPINHERIT` | `0` | inherit properties from tool palette |
| `HPDLGMODE` | `2` | dialog mode (0 none, 1 modal, 2 ribbon) |
| `HPLINETYPE` | OFF | HIDDEN? linetype display for hatch boundaries |
| `HPLASTPATTERN` | ANSI31 | last used pattern |
| `HATCHCREATION`, `HATCHTYPE`, `HATCHBOUNDSET`, `COMPAREHATCH`, `MIRRHATCH`, `PUBLISHHATCH`, `OSNAPHATCH` | | internal/misc flags |

### Pattern library

`data/hatch_patterns.tsv` lists every pattern shipped with 2026 (83 ISO + 72 imperial, merged): ANSI31–38, NET, NET3,
LINE, DOTS, SQUARE, CROSS, DASH, HEX, TRIANG, ZIGZAG, STARS, HONEY, HOUND, PLAST, PLASTI, GRAVEL, EARTH, GRASS,
SAND/AR-SAND, CONC/AR-CONC, BRICK, AR-B816/AR-B816C/AR-B88/AR-BRSTD/AR-BRELM, AR-HBONE, AR-PARQ1, AR-RROOF, AR-RSHKE,
INSUL, CLAY, CORK, FLEX, GRATE, MUDST, SACNCR, STARS, STEEL, SWAMP, TRANS, BOX, BRASS, BRSTONE, ESCHER, GOST_GLASS,
GOST_WOOD, GOST_GROUND, ACAD_ISO02W100…ISO15W100 (ISO hatch equivalents of linetypes), JIS_LC_8, JIS_LC_20, JIS_RC_10,
JIS_RC_15, JIS_RC_18, JIS_RC_30, JIS_STN_1E, JIS_STN_2.5, JIS_WOOD, plus `SOLID` and `ANGLE`.

**Pattern definition (.pat) syntax** (from `acadiso.pat`):

```
*ANSI31,ANSI Iron, Brick, Stone masonry
45, 0, 0, 0, 3.175
*AR-B816, 8x16 block elevation stretcher bond
0, 0, 0, 0, 203.2
90, 0, 0, 203.2, 203.2, 203.2, -203.2
*BRICK,Brick or masonry-type surface
0, 0, 0, 0, 6.35
90, 0, 0, 0, 12.7, 6.35, -6.35
90, 6.35, 0, 0, 12.7, -6.35, 6.35
```
`*NAME, description` then one line per pen group: `angle, x-origin, y-origin, delta-x, delta-y [, dash, -gap, …]`.
Add custom patterns in the "User Defined Hatch Patterns" section of `acadiso.pat` (or a separate .pat on the support
path) and reload with `HATCH` → `?` or restart; `PAT` search paths come from `OPTIONS > Files > Support File Search Path`.

### Gradient fills

`GRADIENT` (alias `G`, `GD` in UI): fills with one/two-colour gradients; types LINEAR, CYLINDER, INVERTED CYLINDER,
SPHERICAL, INVERTED SPHERICAL, HEMISPHERICAL, INVERTED HEMISPHERICAL, CURVED, INVERTED CURVED, INVERSESPHERICAL? —
the dialog lists nine; gradient objects are stored as `HATCH` (`70` = 1) with gradient data. CLI variant: use
`-HATCH` → Properties → Gradient, or set `HPNAME` to a gradient name? Not scriptable cleanly — the GUI dialog is the
normal route. Gradient printing depends on the plotter/PDF driver.

### Why hatch refuses a boundary — fixes

- Boundary not closed → use `BOUNDARY` (pick point) to create a closed polyline/region, or `HPGAPTOL` > 0.
- Island detection ignoring an inner island → `HPISLANDDETECTIONMODE` normal/outer/ignore.
- Boundary lies on a non-visible (frozen/off) layer, or outside the screen view → zoom to it; boundary set must be
  "current viewport" or "existing set".
- Self-intersecting / duplicate objects → `OVERKILL`, then retry.
- Pattern scale too large → pattern fills nothing; too small → `HPMAXLINES` error ("pattern spacing too small").
  Adjust scale or raise `HPMAXLINES`.
- Hatch drawn on the wrong layer/colour → `HPLAYER`/`HPCOLOR` or change with `HATCHEDIT`.

---

## 2. BOUNDARY / REGION (closed-area tools)

`BOUNDARY` (`BO`, `BPOLY`): picks an internal point and creates a closed `LWPOLYLINE` (`HPBOUND=1`) or `REGION`
(`HPBOUND=0`) without duplicates. GUI dialog: Pick Points → "Pick internal point"; Select Objects; Island detection;
Boundary retention; Boundary set; preview.
`-BOUNDARY` (command line, in the console catalogue): prompts `Specify internal point or [Advanced options/Boundary sets/Region type]:`
— in `accoreconsole` the internal point cannot be picked (no screen); the **Select-objects** route or `REGION` works.

`REGION` (`REG`): converts closed objects (circle, closed polyline, spline, ellipse…) into a planar `REGION`.
Then: `UNION`, `SUBTRACT`, `INTERSECT`, `MASSPROP`, `AREA`/`LIST` (area & perimeter), `EXPLODE` back to boundary,
`SECTION` etc. Regions are 2D ACIS regions (also usable with 3D solids in booleans).

---

## 3. WIPEOUT

`WIPEOUT`: masks an area with the background colour.
Options at the first prompt: `Frames` (on/off for all wipeouts), `Polyline` → converts a closed polyline to a wipeout
(the option to use in scripts). Otherwise pick a series of points (rectangular/polygon) → Enter → Enter to accept
the boundary. `WIPEOUTFRAME` (=1 default) controls whether the frames print (0 = no frames, 1 = show & plot,
2 = show, no plot).
Scale/rotate with normal modify commands; `WIPEOUT` entities are `AcDbWipeout` (IMAGE-derived).
Workflow tip: draw the outline with PLINE first, then `WIPEOUT` → `Polyline` → pick it (frame off via `WIPEOUTFRAME 0`
when printing a plan).

---

## 4. Revision clouds — REVCLOUD (2026 behaviour, verified)

`REVCLOUD` in AutoCAD 2026 is **freehand-first**:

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

- `_A` sets minimum and maximum arc length (two values), `_O` converts a closed object (circle/rect/polyline), `_S`
  sets the cloud style, then pick the start point and trace the cloud freehand (GUI).
- To script a rectangular cloud: create a `RECTANG`/closed `PLINE`, then `REVCLOUD _A 40 40 _O <entity> ""`.
- Result is a closed `LWPOLYLINE` with arc bulges (no separate cloud object type any more).
- Sysvars: `REVCLOUDARCVARIANCE` (ON = allow varying arc lengths), `REVCLOUDCREATEMODE` (1 = freehand default),
  `REVCLOUDGRIPS` (ON = show grips on cloud).
- `REVCLOUD` options in older releases (Rectangular/Polygonal) are gone from the 2026 prompt; use the object route.

---

## 5. Quick recipes

```text
# Hatch the inside of a wall polyline with brick at 1:50:
-LAYER S A-HATCH Enter
-HATCH  P BRICK 20 0  S  <inner polyline> Enter Enter
```
```lisp
;; LISP: hatch every closed LWPOLYLINE on layer A-WALL with ANSI31 scale 25
(foreach e (ssname-list (ssget "_X" '((0 . "LWPOLYLINE") (8 . "A-WALL") (70 . 1))))
  (setvar "CLAYER" "A-HATCH")
  (vl-cmdf "_.-HATCH" "_P" "ANSI31" "25" "0" "_S" e "" ""))
```
```text
# Region -> area -> union
REGION  (select circle + inner circle) Enter
SUBTRACT  <outer region> Enter <inner region> Enter
MASSPROP  <region> Enter
```
```text
# Rectangular revision cloud around (5200,3200)-(7600,4300), arc length 40
RECTANG 5200,3200 7600,4300
REVCLOUD _A 40 40 _O L
```
