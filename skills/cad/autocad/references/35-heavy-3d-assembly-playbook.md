# 34 — Heavy 3D playbook: assembly-level projects in AutoCAD 2026 (headless, verified)

A repeatable method for **multi-part 3D solid assemblies** built and verified without the GUI in
`accoreconsole.exe` (AutoCAD 2026, mm, 1:1). Everything below was executed on this machine:

- `scripts/examples/wf4_gear_pump.lsp` — builds a 26-solid external gear pump (m=3, z=18/18) and
  verifies it: **26 solids, 538,615.6 mm³, 2.84 kg estimated, 29 interference pairs all 0 mm³**.
- `scripts/examples/wf4_sheet.lsp` — A3 general-arrangement sheet (5 views, BOM, notes, title block,
  PDF) for that model.
- `scripts/examples/nc_interf_control.lsp` — negative controls that prove the interference test works.
- Solved copy of the whole project: `E:/auto cad ai/01_Mechanical/Gear_Pump_Assembly_3D/`.

## 1. Plan the assembly as a part table first

Write the parts table before any LISP: part no., qty, layer, material/density, how it is modelled,
and the clearance it needs. The gear-pump demo:

| # | part | qty | layer | material (ρ g/cm³) | key dims (mm) |
|---|---|---|---|---|---|
| 1 | housing body | 1 | P-BODY | cast iron 7.2 | 144×90×26, two-bore cavity r30.2 @ (0,0) & (54,0), 6×Ø6.6 bolts, 2×Ø5 dowels, ports Ø14 |
| 2 | front cover | 1 | P-COVER-F | Al 6061 2.7 | z 26–34, 2 bosses r13×4, bores Ø18.04 |
| 3 | rear cover | 1 | P-COVER-R | Al 6061 2.7 | z −12–0, blind Ø5.4×10.2 bolt holes |
| 4 | spur gears | 2 | P-GEAR-D, P-GEAR-I | steel 7.85 | m=3, z=18, α=20°, b=20, bore Ø12.04, backlash 0.12 |
| 5 | shafts | 2 | P-SHAFT | steel 7.85 | Ø12; drive 56 long with 4×2.5 keyseat; idler 46 |
| 6 | parallel key | 1 | P-KEY | steel 7.85 | 4×4×14, 0.05 bottom / 0.30 top clearance |
| 7 | bushings | 4 | P-BUSH | bronze 8.8 | Ø18 OD / Ø12.1 ID × 8 |
| 8 | hex bolts | 6 | P-BOLT | steel 7.85 | M6: head across-flats 10 × 4, shank Ø6 + Ø5.2 tip |
| 9 | washers | 6 | P-WASHER | steel 7.85 | Ø12×1.6, hole Ø6.4 |
| 10 | dowel pins | 2 | P-DOWEL | steel 7.85 | Ø5×14 |

Rules that keep an assembly auditable: **one layer per part** (so `ssget` per layer gives volume,
audit and naming), **no blocks for solids** (INTERSECT/SUBTRACT act on entities), instances created
with `COPY` not re-modelled, all clearances intentional and listed.

## 2. Building blocks (copy these helpers into every job)

```lisp
(defun gp:log (s) (if *gp-log* (write-line s *gp-log*)) (princ (strcat "\n[GP] " s)))
(defun gp:ptstr (x y z) (strcat (rtos x 2 4) "," (rtos y 2 4) "," (rtos z 2 4)))
(defun gp:ss (es / ss) (setq ss (ssadd)) (foreach e es (ssadd e ss)) ss)

;; volume: NO ActiveX in accoreconsole (vlax-ename->vla-object -> nil, getpropertyvalue undefined)
(defun gp:vol (e / ss f ln i v)
  (setq ss (gp:ss (list e)))
  (vl-cmdf "_.MASSPROP" ss "" "_Y" "C:/work/_m.mpr")     ; writes the analysis to a file
  (setq f (open "C:/work/_m.mpr" "r"))
  (while (setq ln (read-line f))
    (if (and (not v) (setq i (vl-string-search "Volume:" ln))) (setq v (atof (substr ln (+ i 8))))))
  (close f) (if v v -1.0))

(defun gp:box (x1 y1 z1 x2 y2 z2)                          ; BOX: 3D first corner, 2D other corner, height
  (vl-cmdf "_.BOX" (gp:ptstr x1 y1 z1) (strcat (rtos x2 2 4) "," (rtos y2 2 4)) (rtos (- z2 z1) 2 4))
  (entlast))

(defun gp:cyl (x y z r h)                                  ; vertical cylinder
  (vl-cmdf "_.CYLINDER" (gp:ptstr x y z) (rtos r 2 4) (rtos h 2 4)) (entlast))

(defun gp:cylax (x1 y1 z1 x2 y2 z2 r)                      ; cylinder along any axis -> keyword _A
  (vl-cmdf "_.CYLINDER" (gp:ptstr x1 y1 z1) (rtos r 2 4) "_A" (gp:ptstr x2 y2 z2)) (entlast))

(defun gp:union (es / ss) (setq ss (gp:ss es)) (vl-cmdf "_.UNION" ss "") (entlast))

(defun gp:sub (target tools / ss1 ss2)                      ; tools: list or pickset; returns target
  (setq ss1 (gp:ss (list target)) ss2 (if (= (type tools) 'PICKSET) tools (gp:ss tools)))
  (vl-cmdf "_.SUBTRACT" ss1 "" ss2 "") target)              ; targets first, Enter, tools, Enter

(defun gp:move (e dx dy dz) (vl-cmdf "_.MOVE" e "" "0,0,0" (gp:ptstr dx dy dz)) e)
(defun gp:copy (e dx dy dz) (vl-cmdf "_.COPY" e "" "0,0,0" (gp:ptstr dx dy dz)) (entlast))
```

**Session setup (non-negotiable):**

```lisp
(setvar "CMDECHO" 1) (setvar "OSMODE" 0) (setvar "FILEDIA" 0) (setvar "CMDDIA" 0)
(setvar "INSUNITS" 4) (setvar "MEASUREMENT" 1) (setvar "DELOBJ" 1) (setvar "SOLIDCHECK" 1)
(setvar "ISOLINES" 0) (setvar "FACETRES" 2.0)
(setvar "COPYMODE" 1)   ;; CRITICAL: default 0 = COPY stays in "multiple" mode and swallows the next command
```

- `entmake` is the fast way to make big closed profiles (a 432-vertex gear outline instantly):
  `(entmake (append (list '(0 . "LWPOLYLINE") '(100 . "AcDbEntity") (cons 8 (getvar "CLAYER")) '(100 . "AcDbPolyline") (cons 90 (length pts)) '(70 . 1)) (mapcar '(lambda (p) (cons 10 (list (car p) (cadr p)))) pts)))`
  then `(vl-cmdf "_.EXTRUDE" (entlast) "" height)`.
- Cutters must **start 1 mm outside** the solid (e.g. cavity cylinders from z −1, height 28 for a
  0–26 block) — a cutter that only touches a face leaves the solid unchanged.
- `SUBTRACT`/`UNION` keep the target entity name; use `(entlast)` after `UNION`, keep the target
  ename after `SUBTRACT`.
- Batch cutters into one `SUBTRACT` pass (build a pickset), not 10 separate calls.

## 3. Involute spur gear (generator, 432 vertices for z=18)

Math (zc teeth, module m, pressure angle α rad, circular backlash j, width b):
`rp = m·zc/2`, `rb = rp·cos α`, `ra = rp + m`, `rf = rp − 1.25 m`, `inv(a) = tan a − a`.
Half tooth angle: pitch `ψp = π/(2·zc) − j/(4·rp)` (j/2 thinned off each gear), base
`ψb = ψp + inv α`; at radius r ≥ rb: `ψ(r) = ψb − inv(arccos(rb/r))`.

```lisp
(defun gp:tan (x) (/ (sin x) (cos x)))
(defun gp:acos (x) (atan (sqrt (max 0.0 (- 1.0 (* x x)))) (min 1.0 (max -1.0 x))))
(defun gp:inv (a) (- (gp:tan a) a))
;; per tooth k (th = 2*pi*k/zc): (rf, th-psib) -> (rb, th-psib) -> 8 points r = rb..ra at th-psi(r)
;; -> tip arc th±psia (2 inner pts) -> 8 points back down at th+psi(r) -> (rb, th+psib) ->
;; (rf, th+psib) -> 2 root-arc points to the next tooth.   z=18 -> 24 pts/tooth = 432.
```

Then EXTRUDE b, SUBTRACT bore (`r = 6.02` for a Ø12 shaft), subtract the keyway box (drive gear),
MOVE to z=3, and for the mating equal gear **ROTATE by half a pitch** (10° for z=18 — pitch is
2π/zc; +10° puts a gap centre facing the first gear's tooth). Backlash 0.12 mm at 54 mm centres
gave exactly **0 mm³** overlap (measured); without thinning the polyline approximation collides by a
few mm³. Tip thickness narrows with z; check `ψ(ra) > 0` or the tip becomes a point (z≥17 fine).

## 4. Standard parts recipes

| part | recipe |
|---|---|
| hex bolt head | hexagon polyline, vertex radius `R = s/√3` (s = across flats: M6 s=10 → R=5.7735), extruded k (M6 k=4, M8 k=5.3, M10 k=6.4); UNION with shank cylinders |
| bolt shank | Ø6 cylinder + stepped Ø5.2 tip (or Ød−0.8) so the simplified threaded part sits in the tapped hole |
| tap drill hole | Ø5.4 (M6), Ø6.8 (M8), Ø8.5 (M10); model threaded holes as the minor/tap Ø — never nominal Ø |
| washer | Ø(2.2d)×1.6 ring minus Ø(d+0.4) hole |
| spring washer / nut | same pattern (hexagon minus Ød hole) |
| bushing | tube = cyl r_out minus cyl r_in (inner cutter 0.5 longer each side) |
| keyway | DIN 6885 for 4×4 key (Ø10–12 shaft): shaft keyseat depth t1 = **2.5**, hub keyway t2 = **1.8**; key 4×4 stands 2.5 above the shaft → 0.3 top clearance (2.5+1.8=4.3 > 4) |
| shaft chamfer | `CONE` base r, top r (= r − chamfer) — CONE accepts `Top radius`; or UNION cone frustum |
| dowel pin | plain Ø5/Ø6 cylinder, 0.02–0.05 smaller than its hole |
| spring | HELIX (turns, radius, height) + SWEEP a Ø wire circle along it (solid) |
| thread | HELIX (pitch = height/turns) + SWEEP profile; keep for hero parts only (slow, heavy) |

Fit table used in the demo: gear bore 12.04 on Ø12 shaft (0.02 radial), bush ID 12.10, bush OD 18.00
in Ø18.04 hole, bolts Ø6 in Ø6.6 clearance holes, bolt tip Ø5.2 in Ø5.4 tap-drill hole, gear tip
r30 inside cavity r30.2, gears z 3..23 inside a 0..26 cavity (3 mm side clearance).

## 5. Verification without ActiveX

**Volumes** — `gp:vol` (MASSPROP → file → parse "Volume:"). Per-part sanity vs hand calculations:
box `L·W·H`; cylinder `πr²h`; bolt 1,565.3 mm³ = hex area 86.6×4 + Ø6 shank + Ø5.2 tip; body
180,024 vs 180,064 calculated (0.02 %). Log each `PART|name|volume` line to `wf4.log`.

**Mass** — Σ(volume × qty × ρ): body 1,296 g + covers 669 g + gears 660 g + shafts 89 g + bolts 74 g
+ bushings 39 g + washers 6 g + dowels 4 g + key 2 g = **2,839 g (2.84 kg)**. Densities (g/cm³):
cast iron 7.2, steel 7.85, Al 6061 2.7, bronze 8.8, brass 8.5, nylon 1.14.

**Interference test (copy + INTERSECT + volume)** — `INTERFERE` is GUI-only; this is the headless
equivalent and it is exact:

```lisp
(defun gp:interf (a b label / ca cb before after news v ss res)
  (setq ca (gp:copy a 100000 0 0) cb (gp:copy b 100000 0 0))  ; copies far away
  (setq before (gp:solid-list))
  (vl-cmdf "_.INTERSECT" (gp:ss (list ca cb)) "")
  (setq news (vl-remove-if '(lambda (e) (member e before)) (gp:solid-list)))
  (setq v 0.0 res nil)
  (cond ((and ca (entget ca)) (setq res ca))     ;; INTERSECT KEEPS the first entity name when a
        ((and cb (entget cb)) (setq res cb))     ;; solid results; on a null solid BOTH are deleted
        (news (setq res (car news))))
  (if res (setq v (gp:vol res)))
  (if (and ca (entget ca)) (vl-cmdf "_.ERASE" ca ""))
  (if (and cb (entget cb)) (vl-cmdf "_.ERASE" cb ""))
  (foreach e news (if (entget e) (vl-cmdf "_.ERASE" e "")))
  (gp:log (strcat "INTERF|" label "|" (rtos v 2 5))) v)
```

- **Always run negative controls** once per session (they proved the test): Ø40 pin through a gear
  → 10,304 mm³; idler rotated −10° (teeth-to-teeth) → 690.5 mm³; same-phase copy → 0.
- Run ~30 pairs for a 26-solid assembly (gear/gear, gear/body, gear/covers, body/covers,
  shaft/gear/bush/cover, key/shaft/gear, bolt/cover/body/washer, washer/cover, dowel/cover/body,
  bush/cover). Total build + 29 checks + save = **~9 s** in accoreconsole.
- Contacts (coincident faces, e.g. washer on cover) give 0 — that is correct, not an error.

**Checklist before calling a 3D project done**

- [ ] solid count matches the BOM qty sum; every part on its own `P-*` layer
- [ ] per-part volumes logged and at least 3 checked by hand formula
- [ ] interference list: every pair 0 (or the intended press fit reported with its micro-volume)
- [ ] negative control shows a positive volume
- [ ] mass estimate with stated densities
- [ ] `SAVEAS 2018` to the deliverable DWG; view set (`VPOINT 1,-1,1`, `ZOOM _E`, `VSCURRENT`)
- [ ] numbers copied into the drawing sheet's verification box (keep them honest — they are measured)

## 6. Assembly sheet from the solid model (A3, 5 viewports) — console-tested recipe

`wf4_sheet.lsp` builds this end-to-end; the non-obvious console facts:

1. **Layout**: `(setvar "TILEMODE" 0)` → `(vl-cmdf "_.-LAYOUT" "_R" "Layout1" "A3-ASSY")` → erase the
   template's default viewport(s) `(69 . 2)` except the always-on id 1.
   `layoutlist` is **not** defined in accoreconsole — iterate layouts via CTAB/`-LAYOUT _S`.
2. **Layers**: `SHEET` (colour 7) for everything drawn in paper space; `V-PORT` (colour 8) with
   `-LAYER ... "_P" "_N" "V-PORT"` (non-plotting) for the viewports.
3. **Text**: `-TEXT` **inherits the last-used justification** — after any `_J _MC` text, a plain
   `-TEXT` is centred on the point. Always pass `"_J" "_L"` for left-aligned text.
4. **Viewport view** (console has no cursor; `MSPACE` may enter the wrong viewport):
   ```lisp
   (vl-cmdf "_.MVIEW" p1 p2)                     ; paper-space corners
   (vl-cmdf "_.ZOOM" "_W" p1 p2)                 ; zoom the PAPER view onto the new viewport
   (vl-cmdf "_.MSPACE")
   (setvar "CVPORT" (cdr (assoc 69 (entget vp)))) ; force the right viewport (setvar works in mspace)
   (vl-cmdf "_.VPOINT" dir)                       ; "0,0,1" top, "0,-1,0" front, "1,0,0" right, "1,-1,1" iso
   (vl-cmdf "_.ZOOM" "_W" c1 c2)                  ; 3D corners centred on the model centre
   (vl-cmdf "_.ZOOM" (strcat (rtos (/ (getvar "VIEWSIZE") vt) 2 6) "XP")) ; see step 5
   ;; recentre exactly with -PAN: displacement = -(target - VIEWCTR) in WCS
   (vl-cmdf "_.-PAN" "0,0,0" disp)
   (vl-cmdf "_.PSPACE")
   (vl-cmdf "_.MVIEW" "_L" "_ON" vp "")           ; lock the view (DXF 90 bit 16384 gets set)
   ```
5. **ZOOM has no Center option in accoreconsole** (prompt: `[All/Extents/Window/Previous/Object]`).
   `ZOOM nXP` behaves **relative** (new view height = old / n), so to hit a target view height
   `vt = paper_height / scale` compute `f = VIEWSIZE / vt` after `ZOOM _W` and call
   `ZOOM <f>XP`; then verify `(cdr (assoc 45 (entget vp)))` equals `vt`.
6. **-PAN** displacement moves the view centre by the negative of the displacement.
7. **-PLOT a layout**: the `-PLOT` chain is
   `-PLOT Y <layout> "DWG To PDF.pc3" "ISO A3 (420.00 x 297.00 MM)" M L N L 1:1 <x,y> Y monochrome.ctb Y N N N <pdf> Y Y`.
   For ISO A3 the printable area is **410 × 263 mm** with the origin at (+5, +16.8) mm: an offset of
   `0,0` shifts the whole sheet by that amount; pass **`-5,-17`** to make paper coordinates exact
   (verified: text at 252.5 mm lands at 252.4 mm).
8. **Per-viewport shade plot**: `(vl-cmdf "_.MVIEW" "_SH" "_W" vp "")` — prompt
   `Shade plot? [As Displayed/Wireframe/Hidden/Visual styles/Rendered]` (`_W` wireframe, `_H` hidden).
   Model-space `-PLOT` has its own `Enter shade plot setting [As displayed/legacy Wireframe/legacy Hidden/Visual styles/Rendered]`
   prompt right after "Plot with lineweights".
9. **Scale caveat (measured 2026-12-18)**: accoreconsole plots of viewport/solid content do **not**
   honour the stored 1:2 exactly — a 100 mm box at view height 144 in a 110×72 viewport came out
   53.2×32.0 mm (×1.065); the pump's front view came out 84.1 mm wide instead of 72 (shaded and in
   wireframe, same in a fresh session, model-space plot too). Paper-space geometry and text are
   exact. **Never trust a plotting scale from the console without a known-length test**; label
   presentation sheets **NTS** (as `wf4_sheet.lsp` does) or measure and correct.
10. **What is GUI-only** (do not script in the console): VIEWBASE / VIEWPROJ / VIEWSECTION,
    FLATSHOT, SOLPROF/SOLVIEW/SOLDRAW, SECTIONPLANE, FILLETEDGE/CHAMFEREDGE picking, RENDER.
    Workarounds: fillet/chamfer in the 2D profile before EXTRUDE, or CONE frustums for chamfers;
    `SECTION` works (leaves a REGION); STLOUT works; VSCURRENT/visual styles work; viewport
    screenshots can be replaced by `VPOINT` + plot.

## 7. Performance notes

- 26 solids + 30 booleans + 29 massprop/intersect checks + SAVEAS ≈ 9 s total.
- Each `gp:vol` costs one MASSPROP (~0.1–0.3 s): fine for tens of calls, avoid thousands.
- Parsing 996-command data: `scripts/acad_lookup.py INTERFERE --cmd` tells you it is GUI-only before
  you waste a test.
- Keep every step logged (`PART|`, `CHECK|`, `INTERF|`, `SAVE|`) to a file — logs are the evidence
  for the final report and for the sheet's verification box.

## 8. Variants / next steps for heavier work

- **Exploded view**: copy every solid, MOVE groups along their axes (+60 Z for cover/bolts, ±X for
  gears), save as `*_exploded.dwg`; no special command needed.
- **Sections**: `SECTION` with `_YZ`/`_ZX`/`_XY` plane → REGION; hatch it on the sheet or measure area.
- **BOM → attributive title block**: keep the `gp:table` text grid (as in wf4_sheet) or use a real
  `ACAD_TABLE` + `-TABLE`; for sheet sets use FIELD/ATTDEF.
- **Parametric robustness**: wrap the generator in one function taking (m z b ...), re-run for a
  family; each run is 10 s so a 50-variant dataset is minutes of unattended compute.
