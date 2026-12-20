# 05 — Inquiry & Measurement Commands

Measuring, counting and reporting commands for AutoCAD 2026 (R25.1): DIST, AREA, MEASUREGEOM, ID, LIST, DBLIST, MASSPROP, STATUS, TIME, COUNT, PROPERTIES and their helpers. Lines marked **(verified)** are literal prompt/result text captured from the AutoCAD 2026 core console (accoreconsole) on this install; other prompt text is standard AutoCAD behaviour. Aliases are from acad.pgp.

## 1. Command map

| Command (alias) | What it reports | Console |
|---|---|---|
| `DIST` (`DI`) | Distance, angle, ΔX/ΔY/ΔZ between two points | yes |
| `AREA` (`AA`) | Area and perimeter of points or objects; Add/Subtract | yes |
| `MEASUREGEOM` (`MEA`) | Distance, radius, angle, area, volume in one looping command | yes |
| `ID` | UCS coordinates of a point | yes |
| `LIST` (`LI`, `LS`, `SHOWMAT`) | Full property list of selected objects | yes |
| `DBLIST` | Property list of every object in the drawing | yes |
| `MASSPROP` | Mass, volume, centroid, moments for regions/solids | yes |
| `STATUS` | Drawing statistics, limits, modes, free disk/memory | yes |
| `TIME` | Date/time statistics and editing timers | yes |
| `COUNT`, `COUNTLIST` | Count blocks/objects; Count palette and table | yes (palette prompts; `COUNTLIST` palette only) |
| `PROPERTIES` (`CH`, `MO`, `PR`, `PROPS`) | Properties palette (geometry + all properties) | no (palette) |
| `QSELECT`, `SELECTSIMILAR` | Selection sets by property / similarity | no / yes (registered) |
| `SETVAR` (`SET`) | Read/set system variables (e.g. `SETVAR ?`) | yes |
| `BOUNDARY` (`BO`), `REGION` (`REG`) | Make a closed polyline/region from an area (for AREA/MASSPROP) | `-BOUNDARY`, `REGION` yes |

Not in this file: `QDIM` (a dimension command — see the dimensions reference); `FIND` (text search/replace — see the text reference); `MEASURE`/`DIVIDE` (draw commands that place points/blocks along an object — see the draw reference).

## 2. DIST — distance and angle

```
Command: DIST
Specify first point: 0,0
Specify second point or [Multiple points]: 100,60
Distance = 116.6190,  Angle in XY Plane = 31,  Angle from XY Plane = 0
Delta X = 100.0000,   Delta Y = 60.0000,   Delta Z = 0.0000
```
**(verified)**

* Coordinates are in the current UCS; the result is also stored in the read-only `DISTANCE` sysvar.
* `Multiple points` chains segments: each leg prints its own distance/angle/deltas.
* `Angle from XY Plane` and `Delta Z` matter for 3D; a 2D answer with a non-zero Z indicates stray elevations.
* Precision follows `LUNITS`/`LUPREC` for lengths and `AUNITS`/`AUPREC` (or degrees) for angles; `ANGDIR`/`ANGBASE` set the zero direction.
* Snapping: use object snaps (`END`, `MID`, `CEN`, `INT`, `PER`, `QUA`) or tracking; with `OSNAPCOORD=2` typed coordinates always win, so type precise points when no snap is available.

## 3. AREA

**Points mode** **(verified)**
```
Command: AREA
Specify first corner point or [Object/Add area/Subtract area] <Object>: 0,0
Specify next point or [Arc/Length/Undo]: 100,0
Specify next point or [Arc/Length/Undo]: 100,60
Specify next point or [Arc/Length/Undo/Total] <Total>: 0,60
Specify next point or [Arc/Length/Undo/Total] <Total>: <Enter>
Area = 6000.0000, Perimeter = 320.0000
```
**Object mode** **(verified)**
```
Command: AREA
Specify first corner point or [Object/Add area/Subtract area] <Object>: _O
Select objects:
Area = 1256.6371, Circumference = 125.6637
```
* Keywords: `O` Object, `A` Add area, `S` Subtract area; inside Add/Subtract you can again pick points or `O` objects, and the prompt shows running `area` and `Total area` values. `Arc` (`A`) and `Length` (`L`) insert curved or measured segments into a point sequence; `Undo` removes the last point; `Total` toggles totals display.
* Objects that report area: closed polylines, circles, ellipses, regions, hatches, planar closed splines, 2D solids. On an **open** polyline AREA treats the shape as closed by the last vertex → first vertex.
* Results are stored in `AREA` and `PERIMETER` (both read-only).
* Area units are squared drawing units (mm² in the metric template). Scaling geometry by factor *k* multiplies area by *k*².
* Gotchas: all points must be coplanar; self-intersecting boundaries give meaningless areas; an object with holes/islands reports the net area only if it really is one object (region/hatch/polyline with inner loops). For a boundary traced from existing lines, run `BOUNDARY` (or `-BOUNDARY` in scripts, which creates a polyline/region per `HPBOUND`) and then `AREA` → `O`.
* `LIST` also fills `AREA`/`PERIMETER` for a selected object; `AREA` → `O` on a 3D solid does not give its surface area — use `MASSPROP`/`MEASUREGEOM` → Volume.

## 4. MEASUREGEOM — one command, five measurements

```
Command: MEASUREGEOM
Enter an option [Distance/Radius/Angle/ARea/Volume/Quick/Mode/eXit] <Distance>:
```
**(verified)** Keywords use the capitalised letters: `_D`, `_R`, `_AN`, `_AR`, `_V`, `_Q`, `_M`, `_X`. MEASUREGEOM **stays active**: after each measurement it returns to this option prompt, so a script must end it with `_X` (otherwise the console hangs).

| Option | Sub-prompts (verified where noted) | Notes |
|---|---|---|
| `_D` Distance | `Specify first point:` → `Specify second point or [Multiple points]:` | Same readout as DIST: `Distance = 116.6190, Angle in XY Plane = 31, Angle from XY Plane = 0` plus `Delta X/Y/Z` |
| `_R` Radius | `Select arc or circle:` | Result is displayed on screen as a tooltip; in our core-console probe nothing was echoed to stdout — use `LIST`/`AREA O` when a script needs the number |
| `_AN` Angle | `Select arc, circle, line, or <Specify vertex>:` → (Enter for 3 points) `Specify angle vertex:` → `Specify first angle endpoint:` → `Specify second angle endpoint:` | Output `Angle = 90°` **(verified)**; an arc/circle/line can be picked directly instead of three points |
| `_AR` Area | `Specify first corner point or [Object/Add area/Subtract area/eXit] <Object>:` → `_O` + `Select objects:` (or points, ending with Enter) | `Area = 6000.0000, Perimeter = 320.0000` for an object **(verified)**; open point chain of 3 points: `Area = 3000.0000, Perimeter = 276.6190` |
| `_V` Volume | `Specify first corner point or [Object/Add volume/Subtract volume/eXit] <Object>:` → `_O` + `Select objects:` | `Volume = 72000.0000` for a 260×40×30 box **(verified)**; also works from corner points |
| `_Q` Quick | hover/click with the cursor | Quick measure tooltips (interactive only) |
| `_M` Mode | switches the active measurement mode | Interactive setting for the command |
| `_X` eXit | — | Leaves MEASUREGEOM |

Script form: `(vl-cmdf "_.MEASUREGEOM" "_AR" "_O" e1 "_X")`, `(vl-cmdf "_.MEASUREGEOM" "_V" "_O" solid "_X")` **(verified sequences)**.

## 5. ID — coordinates of a point

```
Command: ID Specify point: 50,30  X = 50.0000     Y = 30.0000     Z = 0.0000
```
**(verified)**

* Returns the point in the current UCS. The point is stored in `LASTPOINT`, so you can type `@` afterwards to reference it (or use it with `FROM`/`M2P` tracking).
* Practical uses: check the Z elevation of an object snap (endpoint/midpoint/intersection) before drawing at elevation 0; establish a reference point for relative input in scripts; verify that a block/insert sits on the intended coordinate.
* ID does not create or modify geometry.

## 6. LIST and DBLIST

**LIST** **(verified, circle)**
```
Command: LIST
Select objects: 1 found
Select objects: <Enter>
                  CIRCLE    Layer: "0"
                            Space: Model space
                   Handle = 2cd
            center point, X=  50.0000  Y=  30.0000  Z=   0.0000
            radius   20.0000
     circumference  125.6637
              area 1256.6371
```
* Typical fields: LINE (from/to point, length, angle in XY plane, delta); LWPOLYLINE (closed flag, area, perimeter, vertices); ARC (center, radius, start/end angle); ELLIPSE; SPLINE (degree, knots, control/fit points); TEXT/MTEXT (text, style, height, rotation, insertion); INSERT (block name, scale, rotation, attributes); HATCH (pattern, scale, angle, area); 3DSOLID (solid type, position, dimensions, history); DIMENSION (measurement, style, override).
* Output goes to the text window; in the core console it is printed to stdout. On large selections LIST floods the history — prefer `entget` in LISP.
* LIST updates `AREA`/`PERIMETER` for the last object that has them.

**DBLIST** **(verified)**
```
Command: DBLIST
                  3DSOLID   Layer: "0"
                            Space: Model space
                   Handle = 2cf
         History = None
    Show History = No
      Solid type = Box
         Position, X = 50.0000   Y = 30.0000   Z = 0.0000
           Length: 100.0000
            Width: 60.0000
           Height: 50.0000
         Rotation: 0
```
* DBLIST lists **every** object in the drawing; it does not take a selection set (our probe passed entity names and still got the whole database). It dumps the same property details as LIST plus handles; slow on big drawings and floods the console. Use it to inspect a whole test file, or `LIST` for selected objects.

## 7. MASSPROP — mass, volume, centroid

```
Command: MASSPROP
Select objects: 1 found
Select objects: <Enter>
 ----------------   REGIONS   ----------------

Area:                    6000.0000
Perimeter:               320.0000
Bounding box:         X: 0.0000  --  100.0000
                      Y: 0.0000  --  60.0000
Centroid:             X: 50.0000
                      Y: 30.0000
Moments of inertia:   X: 7200000.0000
                      Y: 20000000.0000
Product of inertia:  XY: -9000000.0000
Radii of gyration:    X: 34.6410
                      Y: 57.7350
Principal moments and X-Y directions about centroid:
                      I: 1800000.0000 along [1.0000 0.0000]
                      J: 5000000.0000 along [0.0000 1.0000]

Write analysis to a file? [Yes/No] <N>: _N
```
**(verified, region)**

* Works on **REGION** and **3DSOLID** objects only. For a 3DSOLID the header is `SOLIDS` and the block includes `Mass`, `Volume` (= mass at density 1), bounding box, centroid, moments/products of inertia, radii of gyration and principal moments **(verified on the 5 solids in `out/wf3.log`)**. A box 100×60×50 reported `Volume: 300000.0000`, `Centroid: X 50, Y 30, Z 25` **(verified)**.
* Several objects selected produce one combined report (wf3 selected all five solids and got a single total block) **(verified)**.
* `Write analysis to a file? [Yes/No] <N>:` — answer `Y` to write a `.mpr` report next to the drawing; scripts pass `_N`.
* Volume units are drawing-units cubed (mm³ with `acadiso.dwt`): 1 litre = 1 000 000 mm³; 1 m³ = 1 000 000 000 mm³.
* To measure a 2D closed shape: draw/convert to `REGION` (`REGION` on closed polylines, circles, ellipses, closed splines) and run MASSPROP for area, perimeter, centroid and moments. Meshes/surfaces must be converted (`CONVTOSOLID`) first.
* Volume alternatives: `MEASUREGEOM` → `_V` (`Volume = 72000.0000`) **(verified)**; the Properties palette also shows Volume/Mass for a selected solid; `LIST` does not.

## 8. STATUS

```
Command: STATUS
139 objects in E:\AutoCAD 2026\UserDataCache\en-us\Template\acadiso.dwt
Undo file size:       1.4 KBytes
Model space limits are X:    0.0000   Y:    0.0000  (Off)
                       X:  420.0000   Y:  297.0000
Model space uses       X:    0.0000   Y:    0.0000
                       X:  100.0000   Y:   60.0000
Display shows          X:  287.4972   Y:  113.8190
                       X: 4972.6004   Y: 2767.5491
Insertion base is      X:    0.0000   Y:    0.0000   Z:    0.0000
Snap resolution is     X:   10.0000   Y:   10.0000
Grid spacing is        X:   10.0000   Y:   10.0000

Current space:        Model space
Current layout:       Model
Current layer:        "0"
Current color:        BYLAYER -- 7 (white)
Current linetype:     BYLAYER -- "Continuous"
Current material:     BYLAYER -- "Global"
Current lineweight:   BYLAYER
Current elevation:    0.0000  thickness:    0.0000
Fill on  Grid on  Ortho off  Qtext off  Snap off  Tablet off
Object snap modes:    None
Free dwg disk (E:) space: 516.3 GBytes
Free temp disk (C:) space: 41.9 GBytes
Free physical memory: 14.8 GBytes (out of 31.7 GBytes).
Free swap file space: 5.1 GBytes (out of 34.7 GBytes).
```
**(verified)**

* `n objects in <file>` counts every database entity, including block definitions' contents, sub-entities (attributes, vertices), layouts and paper-space objects. A drawing that "looks empty" can still report hundreds (the template alone reported 139).
* Shows limits vs. extents in use vs. current display window, insertion base (`INSBASE`), snap/grid resolution, the current space/layout/layer/colour/linetype/material/lineweight/elevation/thickness, on/off flags (Fill, Grid, Ortho, Qtext, Snap, Tablet), running object snaps, and free disk/memory.
* Use it as a first diagnostic when a drawing behaves oddly (grid/snap on, strange limits, `Qtext on`, snap mode grabbing points).

## 9. TIME

```
Command: TIME
Current time:             Friday, December 18, 2026  7:41:50:000 AM
Times for this drawing:
  Created:                Wednesday, January 16, 2013  3:05:38:000 PM
  Last updated:           Thursday, January 9, 2025  9:21:13:000 AM
  Total editing time:     0 days 00:00:09:124
  Elapsed timer (on):     0 days 00:00:09:108
  Next automatic save in: 0 days 00:09:59:986

Enter option [Display/ON/OFF/Reset]:
```
**(verified)**

* The command ends at `Enter option [Display/ON/OFF/Reset]:` — press Enter to return to the Command prompt (in the core console the command otherwise waits; QUIT was rejected as an invalid keyword).
* `Display` prints the data again; `ON`/`OFF` start/stop the elapsed timer; `Reset` zeroes the elapsed timer.
* `Created`/`Last updated` are inherited from the template until the drawing is saved as a new file.
* Sysvars: `CDATE` (YYYYMMDD.HHMMSS), `DATE` (Julian), `TDCREATE`, `TDUPDATE`, `TDINDWG` (total editing time in days), `TDUSRTIMER` (elapsed timer, settable to 0), `SAVETIME` (autosave interval, minutes), `DBMOD` (unsaved-change bitmask).

## 10. COUNT and COUNTLIST — counting blocks and objects

**Core console prompts** **(verified)**
```
Command: COUNT
Specify first corner point of the count area or [Current area/Entire model space/Object/Polygonal] <Current area>:_E
Select target objects or [List all blocks] <List all blocks>:
```
* The first prompt defines the **count area**: pick a window, or use `Current area` (the default), `Entire model space` (`_E`), `Object` (use a selected closed object's boundary) or `Polygonal` (draw a polygon). `_E` then Enter at the target prompt completes the command; the console prints nothing further and no palette is drawn **(verified)**.
* Second prompt: pick a block reference to count every instance of that block in the area, or press Enter (`List all blocks`) to count all block references. Other object types can be added to the count list when selected explicitly.
* Count data is saved with the drawing. In the full AutoCAD GUI the **Count palette** (also opened by `COUNTLIST`) appears as you select: it lists each counted item with its count, offers `Add to count` / `Remove from count` controls, an **Insert Table** button (places a table of counts in the drawing) and an **Export** button (writes the count list to a file). Captions/placement vary slightly by release; the palette is not available in accoreconsole.

**Counting without COUNT (scripts, core console)**

```lisp
;; number of inserts of one block in the whole drawing
(setq n (sslength (ssget "_X" '((0 . "INSERT") (2 . "DOOR")))))

;; count every block name and write name,count to a CSV
(defun c:BLKCOUNT (/ ss i e n f tbl rec)
  (setq ss (ssget "_X" '((0 . "INSERT"))) tbl nil)
  (setq i (sslength ss))
  (repeat (sslength ss)
    (setq e (ssname ss (setq i (1- i)))
          n (cdr (assoc 2 (entget e))))
    (setq tbl (if (assoc n tbl)
                (subst (cons n (1+ (cdr (assoc n tbl)))) (assoc n tbl) tbl)
                (cons (cons n 1) tbl))))
  (setq f (open "C:/temp/block-count.csv" "w"))
  (foreach rec tbl (write-line (strcat (car rec) "," (itoa (cdr rec))) f))
  (close f)
  (princ))
```
`ssget "_X"` and `sslength` are the same calls used in our verified probe scripts (`wf1.log`, `wf3.log`); the CSV block above is standard AutoLISP (not run in the probe).

* Block selection with wildcards: `(2 . "DOOR*")`. Filter by layer: add `(8 . "A-DOOR")`.
* GUI alternatives for counting by property: `QSELECT` (filter by object type/property/value, then read the selection count) and `SELECTSIMILAR` (`SELECTSIMILAR` selects all objects sharing the selected object's type/properties; `SELECTSIMILARMODE` controls which properties must match).
* `DATAEXTRACTION` (`DX`) builds tables from block attributes when you need more than counts.
* Sysvars: `COUNTCHECK`, `COUNTCOLOR`, `COUNTERRORCOLOR`, `COUNTERRORNUM` (RO), `COUNTMODE` (RO), `COUNTNUMBER` (RO), `COUNTPALETTESTATE` (RO), `COUNTSERVICE`.

## 11. PROPERTIES, QSELECT, SETVAR

* **PROPERTIES** (`CH`, `MO`, `PR`, `PROPS`, Ctrl+1) — palette with the full property set of the selection, including geometry values (area, length, radius, volume/mass for solids). It is `console=0` / not scriptable in our catalogue; in the core console use `LIST` or `CHPROP`/`CHANGE` instead. `PROPERTIESCLOSE` (`PRCLOSE`) closes it; `QP` toggles Quick Properties.
* **QSELECT** (`Utilities` panel; dialog only, no hyphen variant) — builds a selection set from a property filter; `AI_SELALL`/`ALL` select everything on thawed layers.
* **SELECTSIMILAR** — quick "select all like this"; adjust `SELECTSIMILARMODE`.
* **SETVAR** (`SET`) — `SETVAR ?` lists variables; `SETVAR FILEDIA 0` sets one; `(getvar "NAME")` reads one in LISP. Handy inquiry variables: `ACADVER`, `DWGNAME`, `DWGPREFIX`, `DBMOD`, `EXTMIN`/`EXTMAX`, `VIEWCTR`/`VIEWSIZE`, `LASTPOINT`, `INSUNITS`, `MEASUREMENT`, `PSTYLEMODE`.

## 12. Where the commands live

* Ribbon **Home → Utilities** panel: Measure (`MEASUREGEOM`), `COUNT`, `ID`, `DIST`, `AREA`, `LIST` were grouped under *Utilities* / *Inquiry* in the classic menus.
* Classic **Tools → Inquiry** (menu bar via `MENUBAR 1`): `DIST`, `AREA`, `MASSPROP`, `LIST`, `DBLIST`, `ID`, `STATUS`, `TIME`, `SETVAR`.
* The catalogue category `Utilities` in `data/commands.tsv` holds `MEASUREGEOM`, `ID`, `QSELECT`, `PTYPE`, `AI_SELALL`.

## 13. Gotchas

| Symptom / need | Cause / fix |
|---|---|
| Script hangs after a measurement | `MEASUREGEOM` stays active — exit with `_X`; `TIME` waits at `Display/ON/OFF/Reset` — press Enter. |
| MEASUREGEOM radius prints nothing in console | Radius is shown on-screen only; use `LIST` or `AREA` → `O` for numbers. |
| MASSPROP rejects an object | It accepts only REGION and 3DSOLID; convert closed 2D curves with `REGION`/`BOUNDARY`, meshes with `CONVTOSOLID`. |
| Volume looks huge | It is in units³ (mm³ in acadiso): divide by 1,000,000 for litres, 1,000,000,000 for m³. |
| "Mass" equals "Volume" | MASSPROP assumes unit density; mass is numerically the volume. |
| AREA of an open polyline | Treated as closed by connecting last vertex to first; close the polyline for a true measurement. |
| Area changed after scaling | Area scales by k², volume by k³. |
| AREA/DIST values look rotated | They use the current UCS; `UCS` → `W` for world coordinates, watch `ANGDIR`/`ANGBASE`. |
| `DBLIST` floods the console | It lists the whole database; use `LIST` with a selection or LISP `entget`. |
| COUNT palette does not open in console | Core console runs COUNT without UI (counts are stored); open the drawing in full AutoCAD and run `COUNTLIST` for the palette/table/export. |
| Need a value inside a script | Read `(getvar "AREA")`, `(getvar "PERIMETER")`, `(getvar "DISTANCE")` right after the command. |
| PROPERTIES/QSELECT do nothing in console | Palette/dialog commands (`console=0`); use `LIST`, `CHPROP`, `ssget` filters. |

## 14. System variables for inquiry (defaults from acadiso.dwt)

| Variable | Default | Meaning |
|---|---|---|
| `AREA` | 0.0000 (RO) | last area computed by AREA, LIST or DBLIST |
| `PERIMETER` | 0.0000 (RO) | last perimeter computed by AREA, LIST or DBLIST |
| `DISTANCE` | 0.0000 (RO) | last distance computed by DIST |
| `LASTPOINT` | 0.0000,0.0000,0.0000 | last point entered (reference with `@`) |
| `EXTMIN`, `EXTMAX` | — (RO) | drawing extents (update on ZOOM Extents/REGEN) |
| `VIEWCTR`, `VIEWSIZE` | — (RO) | current view centre and height |
| `DBMOD` | varies (RO) | drawing-modified bitmask (0 = saved) |
| `CDATE`, `DATE` | — (RO) | current date/time as YYYYMMDD.HHMMSS / Julian real |
| `TDCREATE`, `TDUPDATE` | — (RO) | creation / last-update date as Julian real |
| `TDINDWG`, `TDUSRTIMER` | 0.0 (RO) / 0.0 | total editing time (days); elapsed timer (settable to 0) |
| `SAVETIME` | 10 | autosave interval, minutes (0 = off) |
| `INSUNITS`, `MEASUREMENT`, `LUNITS`, `LUPREC` | 4, 1, 2, 4 | drawing units and display precision |
| `COUNTCHECK`, `COUNTCOLOR`, `COUNTERRORCOLOR`, `COUNTERRORNUM`, `COUNTMODE`, `COUNTNUMBER`, `COUNTPALETTESTATE`, `COUNTSERVICE` | 2, 3, 1, 0, 0, 0, 0, 1 | COUNT palette/highlight state (mostly read-only) |

## 15. LISP inquiry snippets

```lisp
;; values left behind by the last command
(getvar "DISTANCE")        ; last DIST / MEASUREGEOM distance
(getvar "AREA")            ; last AREA / LIST area
(getvar "PERIMETER")       ; last perimeter

;; properties of an object without the LIST command
(setq e (entlast) d (entget e))
(cdr (assoc 0 d))          ; object type, e.g. "LWPOLYLINE"
(cdr (assoc 90 d))         ; vertex count of an LWPOLYLINE
(vlax-get (vlax-ename->vla-object e) 'Area)    ; closed curve / region area
(vlax-get (vlax-ename->vla-object e) 'Volume)  ; 3DSOLID volume
(vlax-curve-getDistAtParam e (vlax-curve-getEndParam e)) ; curve length

;; drawing-wide checks
(getvar "EXTMIN") (getvar "EXTMAX")   ; extents
(getvar "DBMOD")                      ; 0 = no unsaved changes
(sslength (ssget "_X" '((0 . "INSERT") (2 . "DOOR"))))
```

`entget` field codes are documented by the verified dumps in `out/entity_dxf_dump.txt` (group 0 = type, 8 = layer, 5 = handle, 90/70 for LWPOLYLINE vertices/flags, 10 = points, 40/41/42 sizes, 1 = text). The ActiveX `Area`/`Volume` properties and `vlax-curve-*` calls are standard AutoLISP/Visual LISP functions.
