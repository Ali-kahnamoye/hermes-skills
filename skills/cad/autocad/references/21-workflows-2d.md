# 2D Drafting Workflows — setup, floor plan, sheet, plot, blocks, xrefs, QA

Step-by-step 2D projects for AutoCAD 2026 with real command-line prompt sequences, from an empty metric template to a plotted PDF.

**Conventions.** Under `Command:` is what AutoCAD prints; the next line is what you type. A leading `_` is the localisation-safe keyword (use it in scripts). Empty line = Enter. `[…]` stands for a shortened option list.

**Verified** = reproduced in the AutoCAD 2026 core console (`accoreconsole` W.60.0.0, `acadiso.dwt`) by `probe/wf1.lsp` / `wf2.lsp` (logs `out/wf1.log`, `out/wf2.log`). Unmarked content is documented behaviour, not probe-verified.

**Projects:** **A** metric floor plan (verified) · **B** layout, viewport 1:50, title block, -PLOT to PDF (verified) · **C** template checklist · **D** dimension styles · **E** layer naming (AIA/ISO) · **F** blocks + tool palettes · **G** xrefs + bind · **H** sheet sets · **I** PDF import / image tracing · **J** title block fields · **K** drawing checks.

---

## A. Project A — metric floor plan in model space (verified in AutoCAD 2026 core console)

**Builds:** 8000 × 6000 mm room, 200 mm walls, 900 mm door with swing arc, furniture symbols, room labels, hatch, four dimensions, a revision cloud, a block with an attribute → 28 entities (24 in `(ssget "_X")`), saved as `wf1.dwg` (2018 format). Layers A-WALL, A-DOOR, A-FURN, A-TEXT, A-HATCH, A-DIMS.

### A0. Session setup

```lisp
(setvar "CMDECHO" 0) (setvar "OSMODE" 0) (setvar "DYNMODE" 0)
(setvar "FILEDIA" 0) (setvar "CMDDIA" 0) (setvar "ATTDIA" 0) (setvar "ATTREQ" 1)
(setvar "INSUNITS" 4) (setvar "MEASUREMENT" 1) (setvar "LUNITS" 2) (setvar "LUPREC" 0)
(setvar "LTSCALE" 30.0) (setvar "PSLTSCALE" 1) (setvar "MSLTSCALE" 1)
```

No snaps, no dynamic input, no dialogs, attributes on the command line. LTSCALE 30 (not 1) because acadiso.lin patterns are sized for ~1 mm plots.

### A1. Linetypes and layers

```
Command: -LINETYPE
Enter an option [?/Create/Load/Set]: _L
Enter linetype(s) to load: CENTER,DASHED,HIDDEN
Enter name of linetype file to search <acadiso.lin>:
Linetype "CENTER" loaded.  Linetype "DASHED" loaded.  Linetype "HIDDEN" loaded.
```

One `-LAYER` call per layer makes it, colours it and weights it (the layer name repeats as the "name list" answer); the other five follow the same shape (`_L DASHED` added for A-FURN):

```
Command: -LAYER
Enter an option [?/Make/Set/New/Rename/ON/OFF/Color/Ltype/LWeight/…/Xref]: _M
Enter name for new layer (becomes the current layer) <0>: A-WALL
Enter an option […]: _C  → New color [Truecolor/COlorbook] : 7  → Name list <A-WALL>: A-WALL
Enter an option […]: _LW → Enter lineweight (0.0mm - 2.11mm): 0.50 → Name list <A-WALL>: A-WALL
Enter an option […]:
```

| Layer | Color | Linetype | Lweight | Holds |
|---|---|---|---|---|
| A-WALL | 7 | Continuous | 0.50 | outer + inner wall rectangles |
| A-DOOR | 3 | Continuous | 0.25 | jambs, leaf, swing arc |
| A-FURN | 6 | DASHED | ByLayer | table, chair, sofa, hex table, spline, donut, xline, point |
| A-TEXT | 2 | Continuous | ByLayer | room names |
| A-HATCH | 8 | Continuous | ByLayer | ANSI31 hatch |
| A-DIMS | 4 | Continuous | ByLayer | dimensions, revision cloud |

### A2. Walls, door, furniture

```
Command: -LAYER  → _S  → A-WALL
Command: RECTANG
Specify first corner point or [Chamfer/Elevation/Fillet/Thickness/Width]: 0,0
Specify other corner point or [Area/Dimensions/Rotation]: 8000,6000
Command: OFFSET
Current settings: Erase source=No  Layer=Source  OFFSETGAPTYPE=0
Specify offset distance or [Through/Erase/Layer] <Through>: 200
Select object to offset or [Exit/Undo] <Exit>:
Specify point on side to offset or [Exit/Multiple/Undo] <Exit>: 4000,3000
Select object to offset or [Exit/Undo] <Exit>:
Command: -LAYER  → _S  → A-DOOR
Command: LINE  → 1000,0 → 1000,200 → Enter      (jamb 1)
Command: LINE  → 1900,0 → 1900,200 → Enter      (jamb 2)
Command: LINE  → 1000,0 → 1000,900 → Enter      (leaf)
Command: ARC
Specify start point of arc or [Center]: _C
Specify center point of arc: 1000,0         Specify start point of arc: 1900,0
… end point or [Angle/chord Length]: _A     Specify included angle: 90
Command: -LAYER  → _S  → A-FURN
Command: CIRCLE    → 4000,3000  → 450
Command: PLINE     → 6000,1000  → 6900,1000  → 6900,1900  → _C
Command: ELLIPSE   → _C  → 2500,4300  → 3300,4300  → 350
Command: POLYGON   → 6  → 6700,4500  → _I  → 500
Command: SPLINE    → 1000,5000 → 2000,5500 → 3000,4900 → 3800,5300 → Enter → Enter → Enter
Command: DONUT     → 150  → 300  → 5000,1500  → Enter
Command: XLINE     → _H  → 4400,3000  → Enter
Command: POINT     → 5200,4200
```

`Command: A → B → C` means "type B, C at each successive prompt". OFFSET to a point inside the rectangle creates the inner wall face — that is `(entlast)`, the hatch boundary in A3. SPLINE needs two extra Enters after the last point (tangents). DONUT makes a closed 2-vertex LWPOLYLINE with constant width; XLINE/RAY are infinite and never plot.

### A3. Text and hatch

```
Command: -LAYER  → _S  → A-TEXT
Command: -TEXT     → 1000,2600  → height 250  → rotation 0  → LIVING ROOM 24 m2
Command: -MTEXT   → 4500,2000  → 7000,2700  → KITCHEN + DINING  → Enter
Command: -LAYER  → _S  → A-HATCH
Command: -HATCH
Specify internal point or [Properties/Select objects/...]: _P
Enter a pattern name or [?/Solid/User defined/Gradient] <ANGLE>: ANSI31
Specify a scale for the pattern <1.0000>: 40
Specify an angle for the pattern <0>: 0
Specify internal point or [Properties/Select objects/...]: _S
Select objects:   1 found                <- inner wall polyline
Select objects:
Specify internal point or [Properties/Select objects/...]:
```

`-MTEXT` repeats `MText:` until an empty line. Verified hatch one-liner: `-HATCH P ANSI31 40 0 S <inner> Enter Enter`. 83 patterns ship in `acadiso.pat`.

### A4. Dimensions

```
Command: (setvar "DIMSCALE" 1.0) (setvar "DIMTXT" 200.0) (setvar "DIMASZ" 180.0) (setvar "DIMEXO" 100.0)
Command: (setvar "DIMEXE" 150.0) (setvar "DIMDEC" 0) (setvar "DIMGAP" 80.0) (setvar "DIMTAD" 1)
Command: (setvar "DIMTIH" 0) (setvar "DIMTOH" 0) (setvar "DIMCLRD" 256) (setvar "DIMCLRE" 256) (setvar "DIMCLRT" 256)
Command: -DIMSTYLE
Current dimension style: ISO-25   Annotative: No
Current dimension overrides:  DIMASZ 180  DIMDEC 0  DIMEXE 150  DIMEXO 100  DIMGAP 80  DIMTXT 200
Enter a dimension style option [ANnotative/Save/Restore/STatus/Variables/Apply/?] <Restore>: _S
Enter name for new dimension style or [?]: ARCH-MM
Command: DIMLINEAR
Specify first extension line origin or <select object>: 0,0
Specify second extension line origin: 8000,0
Non-associative dimension created.
Specify dimension line location or [Mtext/Text/Angle/Horizontal/Vertical/Rotated]: 4000,-1000
Dimension text = 8000
Command: DIMCONTINUE  → 10000,0  ("Dimension text = 2000")  → Enter  → Enter ("Select continued dimension:")
Command: DIMLINEAR     → 8000,0  → 8000,6000  → 9200,3000   ("Dimension text = 6000")
Command: DIMALIGNED    → 6000,1000  → 6900,1900  → 7200,800 ("Dimension text = 1273")
```

DIMCONTINUE chains from the previous dimension's second extension line; the two empty answers end it. Result: four DIMENSION entities measuring 8000, 2000, 6000, 1273.

> **Limitation (verified in AutoCAD 2026 core console):** `DIMDIAMETER`, `DIMRADIUS`, `DIMCENTER` cannot work headless. They prompt `Select arc or circle:`, reject typed points (`*Invalid selection* / Expects a single object.`) and swallow every later command name as a selection. Add them in the GUI, or pass an ename in a real AutoCAD session. `DIMLINEAR`, `DIMCONTINUE`, `DIMBASELINE`, `DIMALIGNED`, `DIMANGULAR`, `DIMORDINATE`, `QDIM`, `DIMTEDIT` accept typed points.

### A5. Revision cloud, block with attribute, save

```
Command: RECTANG  → 5200,3200  → 7600,4300
Command: REVCLOUD
Minimum arc length: 40   Maximum arc length: 40   Style: Normal   Type: Freehand
Specify first point or [Arc length/Object/.../Style/Modify]: _A  → minimum 40  → maximum 40
Select object to convert: <pick the rectangle>      Revision cloud finished.
Command: -LAYER  → _S  → 0
Command: CIRCLE  → 0,0  → 100
Command: LINE    → -150,0  → 150,0  → Enter
Command: LINE    → 0,-150  → 0,150  → Enter
Command: -ATTDEF
Enter an option to change [Invisible/Constant/Verify/Preset] <done>:      <- empty
Enter attribute tag name: NUM
Enter attribute prompt: Number:
Enter default attribute value: A1
Specify start point of text or [Justify/Style]: 0,130
Specify height <50.0000>: 50
Specify rotation angle of text <0>: 0
Command: -BLOCK
Enter block name or [?]: SYM
Specify insertion base point or [Annotate]: 0,0
Select objects: <3 primitives + the attribute>   4 found
Select objects:
Command: -INSERT
Enter block name or [?]: SYM       Specify insertion point or [Basepoint/Scale/…/Rotate]: 3000,3000
Enter X scale factor, … <1>: 1      Enter Y scale factor <use X scale factor>: 1
Specify rotation angle <0>: 0      Number: <A1>: B7
Command: SAVEAS
Enter file format [R14/.../2018(LT2018)/Standards/DXF/Template] <2018>: 2018
Save drawing as <...>: C:/work/wf1.dwg
```

REVCLOUD's verified form is `REVCLOUD _A 40 40 _O <ename> Enter` — `_O` converts the rectangle in place (entity count unchanged). `-ATTDEF` opens with a mode question whose default is `<done>`: the leading empty string is compulsory or the next token is eaten as a mode. The attribute definition must be inside the `-BLOCK` selection set; a second `-INSERT` at `7000,5000 … C2` gave values B7 and C2.

**Gotchas**

| Symptom | Cause / fix |
|---|---|
| Dash-dot layers look continuous | LTSCALE 1 on an 8 m plan; set 30, keep PSLTSCALE/MSLTSCALE 1 |
| Hatch "not closed" | Boundary gap; zoom in, or `-HATCH … S <ename>` on a closed polyline |
| `-INSERT` ignores the attribute | ATTREQ 0 or ATTDIA 1; set ATTDIA 0, ATTREQ 1 |

---

## B. Project B — layout, viewport 1:50, title block, -PLOT to PDF (verified in AutoCAD 2026 core console)

Opens `wf1.dwg`, renames an A4 layout, adds one viewport at 1:50, draws a paper-space title block, plots to `DWG To PDF.pc3` with monochrome.ctb.

```
Command: (setvar "TILEMODE" 0)
Command: (setvar "CTAB" "Layout1")
Command: -LAYOUT
Enter layout option [Copy/Delete/New/Template/Rename/SAveas/Set/?] <set>: _R
Enter layout to rename <Layout1>: Layout1
Enter new layout name: SHEET-A4
Layout "Layout1" renamed to "SHEET-A4".
Command: MVIEW
Specify corner of viewport or [ON/OFF/Fit/Shadeplot/Lock/NEw/NAmed/Object/Polygonal/Restore/LAyer/2/3/4] <Fit>: 15,25
Specify opposite corner: 282,195
Command: MSPACE
Command: ZOOM
Specify corner of window, enter a scale factor (nX or nXP), or [All/Center/Dynamic/Extents/Previous/Scale/Window/Object] <real time>: 1/50XP
Command: PSPACE
```

After `1/50XP` the VIEWPORT reports DXF 41 = 170 (paper height) and 45 = 8500 (view height, model units) → 8500/170 = **50**: the 8000 × 6000 model prints 160 × 120 mm. `nXP` works only inside a viewport. Lock it (`MVIEW` → `Lock`/`ON`) so zooming never changes scale.

Title block in paper space (TILEMODE 0, CLAYER `0`):

```
Command: RECTANG     → 5,5  → 292,205            (A4 landscape frame)
Command: LINE        → 5,160  → 292,160  → Enter
Command: -TEXT   → 10,190  → height 7  → rotation 0  → FLOOR PLAN - GROUND FLOOR
Command: -TEXT   → 10,165  → height 5  → rotation 0  → SCALE 1:50 @ A4   |   ALL DIMENSIONS IN mm
```

### B1. -PLOT answer list

```
Command: -PLOT
Detailed plot configuration? [Yes/No] <No>: _Y
Enter a layout name or [?] <SHEET-A4>: SHEET-A4
Enter an output device name or [?] <None>: DWG To PDF.pc3
Enter paper size or [?] <ANSI A (11.00 x 8.50 Inches)>: ISO A4 (210.00 x 297.00 MM)
Enter paper units [Inches/Millimeters] <Millimeters>: _M
Enter drawing orientation [Portrait/Landscape] <Landscape>: _L
Plot upside down? [Yes/No] <No>: _N
Enter plot area [Display/Extents/Layout/View/Window] <Layout>: _L
Enter plot scale (Plotted Millimeters=Drawing Units) or [Fit] <1:1>: 1:1
Enter plot offset (x,y) <0.00,0.00>: 0,0
Plot with plot styles? [Yes/No] <Yes>: _Y
Enter plot style table name or [?] (enter . for none) <>: monochrome.ctb
Plot with lineweights? [Yes/No] <Yes>: _Y
Scale lineweights with plot scale? [Yes/No] <No>: _N
Plot paper space first? [Yes/No] <No>: _N
Hide paperspace objects? [Yes/No] <No>: _N
Enter file name <C:\...\wf1-SHEET-A4.pdf>: C:/work/wf2_plot.pdf
Save changes to page setup [Yes/No]? <N> _Y
Proceed with plot [Yes/No] <Y>: _Y
Effective plotting area:  200.00 wide by 263.00 high
```

Reading the answers: plot area `L` = whole layout (`W` window, `E` extents); scale `1:1` because paper space is 1:1 mm; `monochrome.ctb` prints all colours black (`acad.ctb` keeps them, `.` = none); the file-name prompt has **no** Y/N for file devices; "Save changes to page setup" `Y` stores device/paper/style in the layout — headless PAGESETUP.

Verified result: 1-page PDF, 96,931 bytes, MediaBox 595 × 842 pt, `/Rotate 270` (A4 landscape as displayed); `SAVEAS 2018` → `wf2.dwg`.

### B2. Paper size gotcha (re-verified in the console)

`?` at the paper-size prompt lists the media, each sheet in both orientations: `"ISO A4 (210.00 x 297.00 MM)"`, `"ISO A4 (297.00 x 210.00 MM)"`, `"ISO full bleed A4 (297.00 x 210.00 MM)"` … `ISO A0`, `ANSI E`. The **name** chooses the sheet; the orientation answer only rotates. Against the wf2 frame (5..292 × 5..205):

| Paper name (orientation L) | Effective plotting area | Outcome |
|---|---|---|
| `ISO A4 (210.00 x 297.00 MM)` | 200.00 × 263.00 | Page rotated, 287 mm-wide frame clipped |
| `ISO A4 (297.00 x 210.00 MM)` | 287.00 × 176.00 | Width fits; height does not — the 7 mm title at y=190 is missing from the PDF |
| `ISO full bleed A4 (297.00 x 210.00 MM)` | 297.00 × 210.00 | Whole frame plots (bbox 5.0..291.9 × 5.0..204.9 mm), both titles present |

Use full bleed for edge-to-edge A4, keep the frame inside y = 17..193 with the standard name, or move to A3. Open the PDF once; "Plot successful" does not mean "fits".

---

## C. New drawing / template setup checklist

Base: `acadiso.dwt` (`E:/AutoCAD 2026/UserDataCache/en-us/Template/`). Actual contents (`out/tmpl_acadiso.dwt.txt`): INSUNITS 4, MEASUREMENT 1, LUNITS 2, LUPREC 4, AUNITS 0, AUPREC 0; LTSCALE/CELTSCALE 1, PSLTSCALE 1, MSLTSCALE 1; DIMSCALE 1, DIMTXT 2.5, DIMASZ 2.5, DIMSTYLE ISO-25; limits 0,0 → 420,297; GRIDMODE 1; one layer `0`, one linetype `Continuous`; styles `Standard`, `Annotative` (arial.ttf); dimstyles `Standard`, `Annotative`, `ISO-25`; layouts `Layout1`, `Layout2` (ISO A4 210×297). `acad.dwt` is the imperial twin (INSUNITS 1, MEASUREMENT 0, DIMSTYLE Standard).

| Step | Command / sysvar | Value | Notes |
|---|---|---|---|
| 1 Units | `-UNITS` or `(setvar "INSUNITS" 4)` | INSUNITS 4, MEASUREMENT 1, LUNITS 2, LUPREC 4, AUNITS 0, AUPREC 0 | -UNITS is absent from the core console |
| 2 Limits | `LIMITS` → `0,0` → `420,297` | LIMCHECK 0 | drives grid and `ZOOM Limits` |
| 3 Layers | `-LAYER` | standard set (section E) | walls, doors, text, dims, hatch, furniture, title block |
| 4 Linetypes / styles | `-LINETYPE _L CENTER,DASHED,HIDDEN "" ""`; `-STYLE` | Standard, Annotative | load linetypes before assigning; text height 0 = asked per text |
| 5 Dim styles | `-DIMSTYLE _S <name>` after DIM* (section D) | from ISO-25 | ARCH-MM-50, ARCH-MM-100, ARCH-ANNO |
| 6 Scale list | `-SCALELISTEDIT` / `SCALELISTEDIT` | 1:20, 1:50, 1:100, 1:200 | drives CANNOSCALE and viewport scales |
| 7 Plot style mode | `PSTYLEMODE` | 1 = CTB, 0 = STB | template decides (`acadiso -Named Plot Styles.dwt` = STB) |
| 8 Page setup | `PAGESETUP` or `-PLOT …` + `Y` at "Save changes to page setup" | DWG To PDF.pc3, full-bleed A4, monochrome.ctb, 1:1 | -PLOT route verified |
| 9 Save template | `SAVEAS` → format `Template` → `acadiso-ARCH.dwt` | — | template folder is set in Options → Files |

Other templates: `acad3D.dwt`, `acadiso3D.dwt`, `-Named Plot Styles` variants, `SheetSets/*.dwt`, `Tutorial-*.dwt`.


---

## D. Creating a dimension style from scratch

A dimstyle is a named snapshot of the DIM* variables. Command-line recipe (used in Project A): set the variables with `(setvar "DIMxxx" value)`, then `-DIMSTYLE` → `_S` → name (verified: `Enter a dimension style option [ANnotative/Save/Restore/STatus/Variables/Apply/?] <Restore>: _S` → `Enter name for new dimension style or [?]: ARCH-MM`). Make it current with `-DIMSTYLE` → `_R` → name (or the `DIMSTYLE` dialog); `_ST` reports style and overrides, `_V` lists variables; DIMTOL/DIMTM/DIMTP add tolerances and DIMCEN draws centre marks. Existing dimensions pick up changes after Restore + `DIMREGEN`.

| Group | Variables | WF1 value | Effect |
|---|---|---|---|
| Scale | DIMSCALE, DIMANNO | 1.0, 0 | global multiplier; DIMANNO 1 = annotative style |
| Text | DIMTXT, DIMTXSTY, DIMTAD, DIMJUST, DIMTIH, DIMTOH, DIMGAP | 200, Standard, 1, 0, 0, 0, 80 | height, style, above line, aligned inside/outside, gap |
| Arrows | DIMASZ, DIMTSZ, DIMSAH, DIMATFIT | 180, 0, 0, 3 | arrow size; DIMTSZ > 0 gives architectural ticks |
| Ext lines | DIMEXO, DIMEXE, DIMCLRD, DIMCLRE, DIMCLRT | 100, 150, 256 ×3 | offset, overshoot, colours (256 = ByLayer) |
| Units | DIMLUNIT, DIMDEC, DIMLFAC, DIMRND, DIMZIN, DIMDSEP, DIMPOST | 2, 0, 1.0, 0, 0, ".", "" | decimal, 0 decimals, true value, suffix " mm" |
| Assoc | DIMASSOC | 2 | 2 associative; 1/0 in headless scripts |

**Fixed vs annotative.** Fixed style: DIMTXT 2.5 with DIMSCALE 50, or the WF1 approach — DIMTXT 200 with DIMSCALE 1 — one style per plot scale, least surprising on a 1:50 A4 sheet (text 4 mm, arrows 3.6 mm printed). Annotative style: DIMANNO 1, DIMTXT 2.5, CANNOSCALE 1:50 — one style for all scales, needs the scale list and `ANNOALLVISIBLE`. Dimensioning in paper space: set DIMLFAC to the inverse viewport scale for true model values.

---

## E. Layers by AIA / ISO standard naming

**AIA CAD Layer Guidelines (US):** `Discipline - Major group - Minor group - Status`. Disciplines: A architectural, C civil, E electrical, F fire protection, I interiors, L landscape, M mechanical, P plumbing, S structural. Status: N new, E existing, D demolished, F future, T temporary, X not in contract. Examples: `A-WALL`, `A-WALL-FULL`, `A-WALL-PRHT`, `A-DOOR`, `A-GLAZ`, `A-FURN`, `A-FLOR`, `A-ANNO-TEXT`, `A-ANNO-DIMS`, `A-ANNO-TTLB`, `S-COLS`, `S-BEAM`, `M-HVAC-SUPP`, `E-POWR`, `P-SANR`.

**ISO 13567 (EU):** a field framework, not a word list: Agent (discipline) – Element – Presentation – Status – optional Sector/Phase/Projection/Scale. Offices keep four or five fields and map Element codes in their own table, e.g. `A-WALL-FULL-N`. Discipline letter leads, status follows the presentation code.

| Command | Use |
|---|---|
| `-LAYER` | command line; verified option list `[?/Make/Set/New/Rename/ON/OFF/Color/Ltype/LWeight/TRansparency/MATerial/Plot/Freeze/Thaw/LOck/Unlock/stAte/Description/rEconcile/Xref]` |
| `LAYER` (LA), `LAYERSTATE`, `LAYTRANS` | dialog (filters, per-viewport freeze); named on/off/freeze/lock snapshots; translate to a `.dws` standard (GUI) |
| `LAYMRG` / `LAYDEL` | merge layers into a target; delete a layer and its contents |
| `LAYOFF`, `LAYISO`, `LAYFRZ`, `LAYLCK`, `LAYULK`, `LAYTHW`, `LAYON`, `LAYVPI`, `LAYMCUR` | object-pick layer switches; LAYVPI = VP-freeze except current |
| `-RENAME`, `MATCHPROP`, `PURGE` | rename; copy properties from an object; purge unused (not in console) |

Layer `0` and `Defpoints` cannot be renamed or deleted; a layer referenced by anything (xref, block, viewport) will not purge; `-LAYER _C 7 A-WALL` needs the layer to exist (`_M`/`_N` first); names are case-insensitive but keep the standard's case. CTB plotting maps by colour, so colour is a plotting decision.

---

## F. Block library + tool palette workflow

**Rules:** block geometry on layer `0`, ByBlock/ByLayer properties; meaningful base point (door corner, column centre); INSUNITS/MEASUREMENT set (and `INSUNITSDEFSOURCE`/`INSUNITSDEFTARGET` = 4) so inserts scale in mm; one `.dwg` per block (`WBLOCK`) or one kit DWG per project; attribute definitions inside the block selection set; test `-INSERT` at two scales.

| Command | Purpose |
|---|---|
| `-BLOCK` / `BLOCK` | define block: name, base point, selection set, Enter (verified headless) |
| `-ATTDEF` / `ATTDEF` | attribute definition; `-ATTDEF` asks modes first, default `<done>` (send an empty line) |
| `-INSERT` / `INSERT` / `CLASSICINSERT` | insert; `-INSERT name point X Y rot [values…]` (verified with values) |
| `-WBLOCK` / `WBLOCK`, `BASE` | write a block/selection to its own DWG; set a drawing's base point |
| `BEDIT`, `BPARAMETER`, `BACTION*`, `BVSTATE`, `BCLOSE`, `BSAVE` | dynamic blocks (GUI only) |
| `BATTMAN`, `ATTSYNC`, `-ATTEDIT`, `ATTEDIT`, `EATTEDIT`, `BURST` | attribute manager, resync, edit, explode-to-text |
| `ATTEXT`, `ATTOUT`, `ATTIN`; `NCOPY`, `EXPLODE` | attribute data in/out (CSV/TXT); copy nested geometry; explode to primitives |

**Tool palettes.** `TOOLPALETTES` opens palettes, `CUSTOMIZE` edits palettes/groups. Fastest build: `ADCENTER` (DesignCenter, Ctrl+2) or `BLOCKSPALETTE`, browse the library folder, drag blocks or drawings onto a palette. Right-click a tool → Properties: default scale, layer, colour override, "Prompt for rotation". Group palettes per discipline; right-click a group → Export `.xtp` to share (palette data lives in the profile under `…\Support\ToolPalette\Palettes\*.atc`, so share the `.xtp` plus the block folder). Command tools and macros can sit on palettes too. GUI only.

---

## G. Xref workflow + bind for delivery

Use xrefs for anything that changes independently: base plan, grid, consultant drawings, title block.

```
Command: -XREF
Enter an option [?/Bind/Detach/Path/Unload/Reload/Overlay/Attach] <Attach>: _A
Enter name of file to attach: C:/projects/base/plan-grid.dwg
Specify insertion point or [Scale/X/Y/Z/Rotate/...]: 0,0
Enter X scale factor, specify opposite corner, or [Corner/Scale/...] <1>: 1   → Y <use X>: Enter   → rotation <0>: Enter
```

- **Attach** brings nested xrefs; **Overlay** ignores them — use Overlay for title blocks so reference loops cannot form.
- Xref layers read `XREFNAME|LAYERNAME` (`PLAN-GRID|A-WALL`); `VISRETAIN` = 1 remembers on/off/freeze/lock in the host.
- Other `-XREF` options: `?` list, `D` detach, `P` path, `U` unload, `R` reload, `B` bind. Palettes: `EXTERNALREFERENCES` / `CLASSICXREF`; GUI attach `XATTACH`; `XCLIP` clip, `XCLIPFRAME` frame, `XOPEN` open, `XDWGFADECTL` fade, `REFEDIT` in-place edit. Keep xrefs beside the host with relative paths; "Unresolved xrefs" on open = broken path: `-XREF` → `P` → name → new path.

**Bind for delivery** (recipient has no xref files):

```
Command: -XREF
Enter an option [?/Bind/.../Attach] <Attach>: _B
Enter Type [Bind/Insert] <Insert>: _B
Enter xref name(s) to bind: *
```

| Type | Layer names after binding | Use |
|---|---|---|
| `Bind` | `XREFNAME$0$LAYERNAME` | standard, avoids collisions |
| `Insert` | `LAYERNAME` (prefix dropped, merged with host layers) | wants the xref to look native; collision risk |

`XBIND` binds single dependent symbols without binding the drawing. `ETRANSMIT` packs DWG + xrefs + fonts + plot styles into one ZIP — often better than binding because the drawing stays editable. After binding, `-PURGE` leftover xref layers.

---

## H. Sheet set workflow overview

`SHEETSET` opens the Sheet Set Manager (Ctrl+4). A sheet set is a `.dst` (XML) file listing subsets and sheets; drawings stay ordinary DWGs.

1. `NEWSHEETSET` (or right-click → New Sheet Set): "An example sheet set" for a ready structure, or "Existing drawings" to build from your layouts.
2. Set the *sheet creation template* to your `.dwt` and the *page setup override file* to a DWT holding the right PAGESETUP per paper; with an override, Plot ignores each drawing's own page setup — the usual way to force plotter/CTB across a project.
3. `OPENSHEETSET` reopens; right-click a subset → New Sheet (sheet = layout, model content via viewports). Drag to reorder; custom properties feed fields.
4. Rename & Renumber; Publish → PDF/DWF, or `PUBLISH` with the set selected for one multi-page PDF. Archive with `ETRANSMIT`; `.dst` stores relative paths.

Sheet-set commands are GUI-only; for headless batch plotting loop `-PLOT` per DWG.

---

## I. PDF import / tracing an image

**PDF import.** `PDFIMPORT` (GUI) or `IMPORT` (console-capable, `FILEDIA 0`): pick page and options — vector geometry as lines/polylines/arcs, hatches as hatches, TrueType text as MTEXT, SHX text as geometry unless `PDFSHXTEXT` converts it, raster content as image or underlay. `PDFATTACH` only attaches the page as an underlay. Sysvars: `PDFIMPORTMODE` (default 6, object types to import), `PDFIMPORTLAYERS` (0 = one layer, 1 = keep PDF layers), `PDFSHX`, `PDFOSNAP` (1 = snap to PDF vectors), `PDFFRAME`. Afterwards: verify scale against a known dimension, `OVERKILL`, `-PURGE`.

**Tracing a raster image.**

1. `IMAGEATTACH` (or `-IMAGEATTACH` / `-IMAGE`): pick PNG/JPG/TIFF, insertion point, scale. `IMAGEFRAME`: 2 = frame hidden but plotted, 1 = visible, 0 = hidden and not plotted.
2. Scale it true: draw a `LINE` over a known dimension, then `SCALE` → image → base point → `R` (Reference) → ends of that line → true length (`ALIGN` also rotates). `IMAGEADJUST` sets brightness/contrast/fade (fade 50–70 helps tracing); `TRANSPARENCY` 1 makes white transparent.
3. Image on a locked `A-IMAGE` layer; draw on top with `PLINE`, `ARC`, `CIRCLE`, `SPLINE`. Object snaps do **not** apply to raster pixels — trace by eye; a vector PDF underlay plus `PDFOSNAP` gives real snaps (underlay extras: `PDFCLIP`, `PDFLAYERS`).
4. Detach the image or freeze the layer; purge; spot-check with `DIST`.

---

## J. Title block with fields

Three mechanisms, in rising automation: **static text** (TEXT/MTEXT, never updates); **attributes** (ATTDEF in a title-block block, filled at `-INSERT` or edited with `-ATTEDIT`/`EATTEDIT`, batch-filled via ATTEXT); **fields** (`%<\Ac…>%` codes, self-updating per FIELDEVAL).

| Data | Code | Source |
|---|---|---|
| Drawing file name | `%<\AcVar Filename \f "%tc1">%` | Drawing |
| Layout / tab name | `%<\AcVar CTAB>%` | Drawing |
| Saved / created date | `%<\AcVar SaveDate \f "yyyy-MM-dd">%`, `CreateDate` | Drawing |
| Title, Author, custom property | `%<\AcDwgProp Title>%`, `Author`, `ProjectNo` | `DWGPROPS` |
| Sheet number / title | `%<\AcSm Sheet.Number>%`, `%<\AcSm Sheet.Title>%` | sheet set |
| Sheet set / subset title | `%<\AcSm SheetSet.Title>%`, `%<\AcSm Subset.Title>%` | sheet set |

Insert a field with `FIELD` once and copy the generated code — format strings vary by locale. `FIELDEVAL` 31 (default) updates on open/save/plot/etransmit; `FIELDDISPLAY` is on-screen shading only; `UPDATEFIELD` or `REGEN` refreshes after edits. `DWGPROPS` sets Title/Subject/Author/custom properties — required before `\AcDwgProp` resolves; empty properties show `####`, as do `\AcSm` fields outside a sheet set.

**Build:** title block in paper space or as a block on `A-ANNO-TTLB`; `-ATTDEF` per variable cell (`SHEET_NO`, `SHEET_TITLE`, `PROJECT`, `SCALE`, `DATE`, `REV`) with the field code as default where it should be automatic; `-BLOCK` it; `-INSERT` per layout with `ATTDIA 0 ATTREQ 1`. Keep rev/date plain when a human must override them.

---

## K. Checking a drawing before delivery

| Command | Finds | Notes |
|---|---|---|
| `AUDIT` | database errors | `Fix any errors detected? [Yes/No] <N>: Y` → `Total errors found N fixed N`; `AUDITCTL` writes a report; runs in console |
| `-PURGE` / `PURGE` | unused layers, blocks, styles, dimstyles, ltypes, plot styles, materials, groups, mlinestyles | `-PURGE` → type or `A` → names `<*>` → verify `N`. Not in core console |
| `OVERKILL` | duplicate/overlapping lines, arcs, coplanar lines | tolerances dialog; run on a copy — can delete intended overlap and break dims/hatches |
| `COUNT` / `COUNTLIST` | object and block counts | GUI; door/window schedules |
| `LIST` / `DBLIST` | entity data / whole database | prints to the text window (`TEXTSCR`); `DBLIST` is huge |
| `DIST`, `AREA`, `ID`, `MEASUREGEOM` | geometry checks | `AREA` → `O` → object gives area + perimeter |
| `MASSPROP` | volume, bounding box, centroid | regions and 3D solids; answers "Write analysis to a file?" |
| `SELECTSIMILAR`, `QSELECT`, `FILTER` | select by property/type | GUI; then `LIST`/`COUNT` |
| `CHPROP`, `CHANGE`, `-FIND` | property edits; text search/replace | scriptable |
| `STATUS`, `TIME`, `SETVAR ?` | extents, limits, modes, editing time, sysvar dump | `STATUS` lists layers in use |

**Release checklist.** 1) `AUDIT` fix, `REGEN`, `ZOOM _E` — stray far-away objects? 2) `LAYISO`/`LAYWALK` — anything on layer `0`/`Defpoints`? 3) `-PURGE` all twice (cascades), `AUDIT` again. 4) `OVERKILL` only on imported PDF/DXF drawings. 5) `COUNT`/`SELECTSIMILAR` for schedules, `AREA O` on rooms. 6) `-FIND` for "??", old project names, `####` fields. 7) A dimension chain must close; `-DIMSTYLE _ST` for the right style. 8) Plot one sheet with the exact `-PLOT` chain, open the PDF, check frame and lineweights. 9) `QSAVE`; `ETRANSMIT` if xrefs/fonts are involved.

---
