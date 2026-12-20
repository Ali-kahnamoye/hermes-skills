# Objects, entities and DXF codes (AutoCAD 2026)

Every graphical object is an **entity** in the drawing database; every table row (layer, style, dimstyle…) is a
**symbol table record**; every container (`BLOCK_RECORD`, `LAYOUT`, `DICTIONARY`, `XRECORD`) is an **object**.
AutoLISP sees them all as DXF lists:

```lisp
(entget (entlast))
;; ((-1 . <Entity name: 2614a8d6e30>) (0 . "LINE") (330 . <Entity name: 2614a8d39f0>) (5 . "2CC")
;;  (100 . "AcDbEntity") (67 . 0) (410 . "Model") (8 . "0") (100 . "AcDbLine")
;;  (10 0.0 0.0 0.0) (11 100.0 0.0 0.0) (210 0.0 0.0 1.0))
```

`data/entity_dxf_dump.txt` holds real 2026 `entget` dumps (verified headless in `accoreconsole`, see
`scripts/examples/dump_entity_dxf.lsp`) for 25+ entity types and all main tables. The tables below summarise them.

---

## 1. The common part of every entity (AcDbEntity)

| Code | Meaning | Notes |
|---|---|---|
| `-1` | Entity name (ename) | runtime-only handle to the object, not saved |
| `0` | Entity type | `"LINE"`, `"LWPOLYLINE"`, `"INSERT"`, `"DIMENSION"`, … |
| `5` | Handle | hex string, unique in drawing, persistent; `(handent "2CC")` → ename |
| `330` | Owner handle (soft pointer) | usually the `BLOCK_RECORD` of model/paper space or the parent block |
| `102` | Reactor / application groups | `{ACAD_REACTORS`, `{ACAD_XDICTIONARY` … `}` |
| `100` | Subclass marker | `AcDbEntity`, then `AcDbLine`, `AcDbPolyline`, `AcDbText`, … (order matters for `entmake`) |
| `67` | Paper space flag | 0/absent = model space, 1 = paper space (layout) |
| `410` | Layout tab name | `"Model"`, `"Layout1"` … (newer alternative to 67) |
| `8` | Layer name | `"0"`, `"A-WALL"` |
| `6` | Linetype | `"BYLAYER"` (default), `"BYBLOCK"`, `"DASHED"` … |
| `62` | Colour number | 0 = BYBLOCK, 256 = BYLAYER, 1–255 ACI, negative = layer off |
| `420` | True colour | 24-bit RGB integer, e.g. `(420 . 16711680)` = red; overrides 62 |
| `430` | True colour name | colour-book name |
| `370` | Lineweight | enum: −3 default, −2 BYBLOCK, −1 BYLAYER, 0…211 = 0.00…2.11 mm (×100) |
| `48` | Linetype scale | `LTSCALE`-relative object scale |
| `60` | Visibility | 0 visible, 1 invisible |
| `440` | Transparency | 0 = opaque … 33554687 (0x020000FF) = 90 % transparent; BYLAYER = 0x01000000? use `-TRANSPARENCY`/`setpropertyvalue` |
| `39` | Thickness | extrusion thickness (2D object → 3D) |
| `210` | Extrusion direction | normal vector, default `(0 0 1)`; OCS for 2D objects |
| `38` | Elevation | OCS elevation (points are in OCS!) |
| `440`? | — | |

**Coordinates**: for 2D entities the `10/11/…` points are in the **Object Coordinate System** (OCS) defined by
code `210`. With the default normal `(0 0 1)` OCS = WCS. Use `(trans pt 0 1)` / `(trans pt normal ocs→wcs)` to convert.

---

## 2. Entity catalogue (graphical objects)

### 2.1 Linework

| Entity | Created by | Key DXF codes (see dump) |
|---|---|---|
| `LINE` | LINE, XLINE?/RAY? no | `10` start, `11` end, `210`; `39` thickness |
| `XLINE` | XLINE | `10` base point, `11` unit direction vector (both WCS), `100 AcDbXline` |
| `RAY` | RAY | `10` start, `11` unit direction |
| `LWPOLYLINE` | PLINE, RECTANG, POLYGON, DONUT, REVCLOUD, BOUNDARY | `90` vertex count, `70` flags (1=closed, 128=plinetype), `43` const width, `38` elevation, then per vertex `10` (x,y pair is a 2-element list `(10 x y)`), `40`/`41` start/end width, `42` bulge, `91` vertex id |
| `POLYLINE` + `VERTEX`* + `SEQEND` | 3DPOLY (3D polyline, `70 . 8`), legacy 2D heavy polylines, polygon/ polyface meshes (`70` bits 16/64) | header `66 . 1`, `70` flags, `71/72` mesh M/N counts, `10` elevation, `210`; vertices as separate `VERTEX` entities until `SEQEND` |
| `CIRCLE` | CIRCLE, DONUT? no | `10` centre, `40` radius |
| `ARC` | ARC | `10` centre, `40` radius, `50` start angle (radians), `51` end angle, CCW |
| `ELLIPSE` | ELLIPSE | `10` centre, `11` major-axis endpoint vector (relative to centre), `40` minor/major ratio, `41` start param, `42` end param (radians; full = 0…6.28319), `210` |
| `SPLINE` | SPLINE | `70` flags (1 closed, 2 periodic, 8 rational, 16 planar, …1064 seen for fit-points), `71` degree, `72` knot count, `73` control-point count, `74` fit-point count, `42/43/44` tolerances, `40` knots, `10` control points, `11` fit points |
| `POINT` | POINT, DIVIDE, MEASURE | `10`, `50` angle of X axis for PDMODE display; PDMODE/PDSIZE sysvars control look |
| `HELIX` | HELIX | spline-like `AcDbHelix` with `40` base radius, `41` top radius, `42` turns, `50` turn height, `90` + `10` axis points |
| `MLINE` | MLINE | `2` style name, `340` style id, `40` scale, `70` justification, `71` open/closed flags, `72` element count, `73/74` vertex/ element counts, then vertex `10` + direction `12/13` + element offsets `41`/`45`… |
| `3DFACE` | 3DFACE | `10 11 12 13` corners (WCS), `70` invisible-edge flags (bit 1=1st edge … 8=4th) |
| `SOLID` | SOLID, (TRACE) | `10 11 12 13` corners; order 1-2-4-3; `39` thickness |
| `WIPEOUT` | WIPEOUT | an `IMAGE`-like entity (`AcDbWipeout`) with `10/11`, `12/13` clip corners, raster mask |
| `TRACE` | TRACE | legacy wide line, same codes as SOLID |
| `OLE2FRAME` | INSERTOBJ | `1` OLE data (binary), `70/90` flags, `10 11` corners |
| `REGION` | REGION, BOUNDARY | `AcDbModelerGeometry`: ACIS data in `1` groups (binary text, opaque); mass properties via `MASSPROP`; geometry via `getpropertyvalue`/`vla-get-*` or `-MASSPROP` |
| `3DSOLID` | BOX, CYLINDER, EXTRUDE, REVOLVE, LOFT, SWEEP, UNION/SUBTRACT/INTERSECT, PRESSPULL | same ACIS container (`AcDbModelerGeometry`), `70` 1=solid; use `massprop`/`SOLIDEDIT`/`vla-` methods, not DXF editing |
| `BODY` | ACIS body (no volume), e.g. `ACISIN` | ACIS container |
| `SURFACE` | LOFT/SWEEP/REVOLVE/EXTRUDE with SURFACE mode, PLANESURF, SURFNETWORK… | `AcDbSurface` with NURBS info; `getpropertyvalue` for area etc. |
| `MESH` | MESH, MESHSMOOTH, 3DMESH→MESH? | subdivision mesh (`AcDbSubDMesh`): `92` subdivision level, `72`/`91` vertex counts, `10` vertices, `91` face lists |
| `3DMESH`? legacy | legacy `AcDbPolygonMesh`/`AcDbPolyFaceMesh` → two `POLYLINE` variants (see above) |

### 2.2 Text, dimensions, annotation

| Entity | Created by | Key DXF codes |
|---|---|---|
| `TEXT` | TEXT/-TEXT, DTEXT | `10` insertion, `11` second alignment point, `40` height, `1` string, `50` rotation, `41` width factor, `51` oblique, `7` text style, `71/72/73` generation & justification (72=0 left,1 centre,2 right,3 aligned,4 middle,5 fit; 73 0 baseline,1 bottom,2 middle,3 top), `210` |
| `MTEXT` | MTEXT/-MTEXT | `10` insertion, `40` nominal height, `41` reference rectangle width, `46` height of box, `71` attachment point (1 TL … 9 BR), `72` drawing direction (5 = by style), `1` text (may be split over several `3` groups >250 chars), `7` style, `11` X-axis direction vector, `42` text height, `43` actual height, `44` line spacing factor, `73` line spacing style, `50` rotation |
| `ATTDEF` | ATTDEF/-ATTDEF | like TEXT plus `100 AcDbAttributeDefinition`: `1` default value (may be split), `2` tag, `3` prompt, `70` flags (1 invisible, 2 constant, 4 verify, 8 preset), `73` field length, `74` vertical alignment, `280` lock position, `280`? multiple lines |
| `ATTRIB` | INSERT (values for attributes) | `100 AcDbAttribute`: `1` value, `2` tag, `70` flags, `73` field length, `74` valign, `280` lock; belongs to an INSERT which is followed by ATTRIBs and a `SEQEND` |
| `DIMENSION` | all DIM* commands | `2` block name (`*D1` anonymous geometry block), `3` dimstyle name, `10` definition point (dimension line), `11` text midpoint, `12` insertion point for clones, `13/14` extension line origins, `15`? (diameter/radius second point), `16` arc definition point, `70` dimension type (bit flags: 0 rotated/horiz/vert, 1 aligned, 2 angular, 3 diameter, 4 radius, 5 angular 3-point, 6 ordinate + bits 32/64/128 block referenced / text at 11 /…) — the seen value `70 . 32` = aligned-family? In dump: `(70 . 32)` with `AcDbAlignedDimension` + `AcDbRotatedDimension` = rotated linear dim, `1` text override (`""` = measurement), `42` actual measurement, `71` attachment point, `72` line spacing? `41` line spacing factor, `51/52/53/54` rotation angles of extension lines, `280` version, subclasses `AcDbAlignedDimension` (13,14,50,52), `AcDbRotatedDimension`, `AcDbRadialDimension`, `AcDbDiametricDimension`, `AcDb2LineAngularDimension`, `AcDb3PointAngularDimension`, `AcDbOrdinateDimension`. Dimension geometry lives in the anonymous block named by code `2`. |
| `LEADER` | LEADER / QLEADER | `3` dimstyle, `71` arrow head flag, `72` path type, `73` creation flag, `75` hookline, `76` hookline direction, `40` text height, `41` text width, `10` vertices (repeated), `210`, `211` X direction, `340` annotation reference (MTEXT…) |
| `MULTILEADER` | MLEADER | `300` context data, `340` MLEADERSTYLE, `90` leader count, `10`? vertex list, `304` leader line content text, `174`? — complex; get data via `vla-get-*` or dump with `entget` (see `data/entity_dxf_dump.txt` for the simple ones). Style in `MLEADERSTYLE` objects (ACAD_MLEADERSTYLE dictionary) |
| `TOLERANCE` | TOLERANCE | `1` text (GDT frame string with `{\Fgdt;...}`), `3` dimstyle, `10` insertion, `11` X direction, `40` height, `50`? |
| `TABLE` (`ACAD_TABLE`) | TABLE | `AcDbBlockReference`-like: `2` block name (`*T1`), `10` insertion, `340` TABLESTYLE, `141` width, `142` height, `343` cells override; internal data in extension dictionary — edit with `TABLE`/`TABLEDIT` or ActiveX (`GetCellValue`… ) |
| `MLEADERSTYLE` | MLEADERSTYLE | dictionary object, not an entity (in `ACAD_MLEADERSTYLE`) |
| `FIELD` | FIELD | not an entity — text with field codes like `%<\AcVar Date \f "yyyy-MM-dd">%` |

### 2.3 Blocks, attributes, references

| Entity/object | Codes | Notes |
|---|---|---|
| `BLOCK_RECORD` table record | `2` name, `340` layout handle, `70` insertion units, `280` explodable, `281` scalable, `282`? | the table of block *definitions*; `*Model_Space`, `*Paper_Space`, `*Paper_Space0`, anonymous `*U##`, dynamic `*D##` |
| `BLOCK` … `ENDBLK` | `2` name, `10` base point, `70` flags, `3` block name, `1` xref path, `70` xref flags | the definition entities live between BLOCK and ENDBLK in the block itself (not in model space) |
| `INSERT` | `2` block name, `10` insertion point, `41/42/43` X/Y/Z scale, `50` rotation, `66` attributes-follow flag (1), `70/71` column/row counts for MINSERT, `44/45` column/row spacing | when `66 . 1` the INSERT is followed by `ATTRIB` entities and a `SEQEND` |
| `ATTRIB` | see above | `(entnext insert)` walks to first ATTRIB; `SEQEND` ends |
| `MINSERT` | grid insert: `INSERT` with `70/71` counts | |
| `XREF` | an `INSERT` whose `BLOCK_RECORD`/`BLOCK` is flagged external (`BLOCK` `70` bit 4? xref flag) and path in `BLOCK` `1` | `XATTACH` creates; layers named `xrefname|layer` |

### 2.4 Hatch, viewports, underlays

| Entity | Key codes |
|---|---|
| `HATCH` | `2` pattern name (`"ANSI31"`, `"SOLID"`), `70` solid fill flag, `71` associative, `91` number of loops, `92` boundary path type flag (1 external, 2 polyline, 16? derived), `72` has bulge, `73` is closed, `93` number of edges/vertices, `10/11` edges, `40` radius, `50/51` angles, `97` source boundary object count, `330` soft pointers to boundary entities, `75` hatch style (0 normal, 1 outer, 2 ignore), `76` pattern type, `52` pattern angle, `41` pattern scale, `77` double flag, `78` pattern line count, `53` angle, `43/44` base point, `45/46` offset, `79` dash count, `47` pixel size, `98` seed points |
| `VIEWPORT` | `10` centre (paper space), `40` width, `41` height, `68` status, `69` viewport id, `12` view centre (DCS), `22`? , `45` view height (model units), `13/23` snap base, `14/24` snap spacing, `15/25` grid spacing, `16` view direction, `17` view target, `42` lens length, `43/44` front/back clip, `50` snap angle, `51` twist angle, `72` circle zoom %, `90` flags (bit 16384 = locked? use `(cdr (assoc 90 ...))` bits: 1 on, 16384 locked, 32768?), `340`? | scale factor = `45 / 41` (model units per paper mm), see WF2 (41=170, 45=8500 → 1:50) |
| `IMAGE` | `10` insertion (WCS), `11/12` U/V pixel vectors, `13` image size in pixels, `23`? , `340` IMAGEDEF, `70` display options, `71/72`? , `280` clipping, `281/282/283` brightness/contrast/fade, `360` IMAGEDEF_REACTOR |
| `PDFUNDERLAY` / `DWFUNDERLAY` / `DGNUNDERLAY` | `10/11/12` transform, `13` scale, `340` UNDERLAY definition object, `70` flags, `280` clipping flag |
| `GEOMAPIMAGE`? | (geolocation map image, optional) |

### 2.5 Tables (symbol table records) — all dumped in `data/entity_dxf_dump.txt`

| Table | Record type | Key codes |
|---|---|---|
| Layer | `LAYER` | `2` name, `70` flags (1 frozen, 4 locked, 16 xref-dependent…), `62` colour (negative when layer off), `420` true colour, `6` linetype, `370` lineweight, `390` plot style handle, `290` plot flag, `347` material, `440` transparency |
| Linetype | `LTYPE` | `2` name, `3` description, `72` alignment (`65`=A), `73` dash count, `40` pattern length, `49` dash lengths (+dash/−gap/0=dot), `74` complex flag, `75/340/46/50/44/45/9` shape data |
| Text style | `STYLE` | `2` name, `70` flags (1 shape-file style, 4 vertical), `40` fixed height (0 = variable), `41` width factor, `50` oblique, `71` generation (2=backwards, 4=upside-down), `42` last height, `3` font file, `4` bigfont file, `1000`? extended font data (XSCALE?) |
| Dimstyle | `DIMSTYLE` | `2` name, `70` flags, `3–7` DIMBLK/DIMBLK1/2 names, `40` DIMSCALE, `41` DIMASZ, `42` DIMEXO, `43` DIMDLI, `44` DIMEXE, `45` DIMRND, `46` DIMDLE, `47` DIMTP, `48` DIMTM, `140` DIMTXT, `141` DIMCEN, `142` DIMTSZ, `143` DIMALTF, `144` DIMLFAC, `145` DIMTVP, `146` DIMTFAC, `147` DIMGAP, `148` DIMALTRND, `71–78` DIMTOL/DIMLIM/DIMTIH/DIMTOH/DIMSE1/DIMSE2/DIMTAD/DIMZIN, `170–178` DIMALT/DIMALTD/DIMTOFL/DIMSAH/DIMTIX/DIMSOXD/DIMCLRD/E/T, `270–289` DIMUNIT/DIMDEC/DIMTDEC/DIMALTU/DIMALTD/DIMTOH? DIMLUNIT/DIMDSEP/DIMTMOVE/DIMFIT/DIMUPT/DIMATFIT/DIMARCSYM, `340` DIMTXSTY, `341` DIMLDRBLK, `371/372` DIMLWD/DIMLWE, `172`? |
| UCS | `UCS` | `2` name, `70` flags, `10` origin, `11` X axis, `12` Y axis, `79` ortho type, `146` elevation |
| View | `VIEW` | `2` name, `40/41` height/width, `10/11` centre & direction, `12` target, `42` lens, `43/44` clip, `50` twist, `71` view mode, `281` render mode |
| Viewport config | `VPORT` | `2` name (`*Active`), `40/41` height/width, `10/11` centre, `12/13` view centre & snap base, `14/24` snap, `15/25` grid, `16` direction, `17` target, `42` lens, `43/44` clip, `50` snap rot, `51` twist, `71` view mode, `72` circle zoom, `73` fast zoom, `74–78` ucs flags, `281` render mode |
| App id | `APPID` | `2` name (for XDATA `regapp`) |
| Block | `BLOCK` | `2` name, `70` flags, `10` base point, `3` name, `1` xref path, `4`? |
| MLine style | in `ACAD_MLINESTYLE` dictionary | `2` name, `70` flags, `3` description, `51/52/53` fill/angles, `62` fill colour, `71` element count, then per element `49` offset, `62` colour, `6` linetype |
| Scale list | `SCALE` objects | `300` name, `340`? actual ratio in `144`/`145`? (annotation scales, `SCALELISTEDIT`) |

---

## 3. Verified `entget` highlights (from `data/entity_dxf_dump.txt`)

```
LINE  (0 . "LINE") (5 . "2CC") (8 . "0") (10 0.0 0.0 0.0) (11 100.0 0.0 0.0) (210 0.0 0.0 1.0)
LWPOLYLINE (90 . 3) (70 . 1) (43 . 0.0) (38 . 0.0) (10 0.0 20.0) (40 . 0.0) (41 . 0.0) (42 . 0.5) …
        -> 3 vertices, closed (70=1), first vertex has bulge 0.5 (semicircle), list pairs (10 x y)
CIRCLE (10 200.0 0.0 0.0) (40 . 25.0)
ARC    (10 300.0 0.0 0.0) (40 . 30.0) (50 . 0.0) (51 . 1.5708)   -> 90° counter-clockwise from 0
ELLIPSE (10 400.0 0.0) (11 60.0 0.0) (40 . 0.333333) (41 . 0.0) (42 . 6.28319)
TEXT   (10 0.0 120.0 0.0) (40 . 5.0) (1 . "SAMPLE TEXT") (7 . "Standard") (71 . 0) (72 . 0) (73 . 0)
MTEXT  (10 0.0 160.0) (40 . 5.0) (41 . 100.0) (71 . 1) (72 . 5) (1 . "SAMPLE MTEXT LINE1\PLINE2") (7 . "Standard")
HATCH  (2 . "ANSI31") (70 . 0) (71 . 1) (91 . 1) (92 . 1) (93 . 1) (72 . 2) (10 150.0 60.0) (40 . 25.0) (50 . 0.0) (51 . 6.28319)
       (75 . 1) (76 . 1) (52 . 0.0) (41 . 1.0) (78 . 1) (53 . 0.785398) (43 . 0.0) (44 . 0.0) (45 . -2.24506) (46 . 2.24506)
DIMENSION (70 . 32) (2 . "*D1") (10 100.0 -20.0) (11 50.0 -18.0986) (42 . 100.0) (3 . "ISO-25")
       (13 0.0 0.0) (14 100.0 0.0) (100 . "AcDbAlignedDimension") (100 . "AcDbRotatedDimension")
INSERT (66 . 1) (2 . "DXFTEST") (10 1000.0 900.0) (41 . 1.0) (42 . 1.0) (43 . 1.0) (50 . 0.0) (70 . 0) (71 . 0)
       -> followed by ATTRIB (1 . "VAL1") (2 . "TAGX") … and SEQEND
3DSOLID (100 . "AcDbModelerGeometry") (70 . 1) (1 . "…ACIS text…")   -> never edit by hand
REGION  same ACIS container (70 . 1)
3DFACE (10 …) (11 …) (12 …) (13 …) (70 . 0)
POLYLINE 3D: (100 . "AcDb3dPolyline") (66 . 1) (70 . 8) … then VERTEX (70 . 32) (10 x y z) … SEQEND
MLINE (2 . "STANDARD") (40 . 20.0) (70 . 0) (71 . 1) (72 . 2) (73 . 2) (10 0.0 40.0) (11 …) offsets (41 . 0.0) (41 . -20.0)
```

Template (`tmpl_acadiso.dwt`) contents: layer `0` (color 7, Continuous); linetype `Continuous`; text styles
`Standard`, `Annotative` (font arial.ttf 2.5); dimstyles `Standard`, `Annotative`, `ISO-25`; layouts `Model`,
`Layout1` (tab 1), `Layout2` (tab 0) — see `data/tmpl_acadiso.dwt.txt`.

---

## 4. Working with entities in AutoLISP

```lisp
(setq e (entlast))                 ; last entity
(setq d (entget e))                ; DXF list
(setq d (entget e '("*")))         ; all, including xdata of every app
(setq d (entget e '("MYAPP")))     ; + xdata for MYAPP
(entmod d)                         ; write changes back (after (subst new old d) or (entmod (append ...)))
(entupd e)                         ; regenerate polyline/solid after modifying sub-entities
(entdel e)                         ; delete (and undelete if called again before QUIT)
(setq n (entnext e))               ; next entity in database (ENTITIES section order == creation order)
(handent "2CC")                    ; ename from handle string
(entmake '((0 . "LINE") (8 . "0") (10 0.0 0.0 0.0) (11 10.0 0.0 0.0)))   ; create, returns list
(entmakex ...)                     ; create, returns ename
```

**entmake rules**: you must not include `-1`, `5`, `330`; include `100` subclass markers when the entity is complex
(LWPOLYLINE needs `(100 . "AcDbEntity") (100 . "AcDbPolyline")`; HATCH is impractical with entmake — use `-HATCH`
or `(command "_.-HATCH" ...)`; 3DSOLID/REGION can only be made by commands).

`entmod` cannot change: `0` type, handles, owner, or most of `DIMENSION` (edit its style block), nor solid geometry.

### Selection-set filters (used constantly in scripts)

```lisp
(ssget "_X")                                        ; all entities in the drawing (all spaces)
(ssget "_X" '((0 . "LINE")))                        ; one type
(ssget "_X" '((0 . "LWPOLYLINE,ARC,CIRCLE")))       ; any of the comma list
(ssget "_X" '((0 . "INSERT") (8 . "A-DOOR")))       ; AND
(ssget "_X" '((0 . "*TEXT")))                       ; wildcards: TEXT, MTEXT, ATTDEF, ATTRIB
(ssget "_X" '((0 . "LINE") (-4 . "<OR") (62 . 1) (62 . 2) (-4 . "OR>")))
(ssget "_X" '((0 . "LWPOLYLINE") (70 . 1)))          ; closed polylines: bit test? (70 . 1) needs bitwise check in lisp
(ssget "_X" '((-4 . "<AND") (0 . "INSERT") (66 . 1) (-4 . "AND>")))   ; blocks with attributes
(ssget "_X" '((-3 ("MYAPP" (1000 . "TAG*")))))      ; xdata filter
(ssget ":L" ...)                                    ; :L = selected only ():E = everything in selection
```
Use `ssname`, `sslength`, `ssadd`, `ssdel`, `ssmemb`; `ssget "L"` = last object picked/created; `"P"` = previous set;
`"I"` = implied. In accoreconsole use `"_X"` (non-interactive) — window picks need a screen.

### XDATA and extension dictionaries

```lisp
(regapp "MYAPP")                                            ; register the app name once per drawing
(entmod (append (entget e) (list (list -3 (list "MYAPP" (cons 1000 "hello") (cons 1070 42))))))
(assoc -3 (entget e '("MYAPP")))                            ; read it back
(setq ed (cdr (assoc 360 (entget e))))                      ; extension dictionary of an entity
(dictsearch ed "MYAPP_DICT")                                ; find text drawn on a dimension/object
```
`XRECORD` stores arbitrary data (dictionary entries) — `(dictadd dict "key" (entmakex '((0 . "XRECORD") (100 . "AcDbXrecord") (1 . "data"))))`.

### Anonymous blocks created by AutoCAD

- `*D1`, `*D2` … dimension geometry blocks (one per dimension or shared dim block) — do not edit.
- `*U1` … anonymous blocks created by e.g. ARRAY, dynamic block internal blocks.
- `*T1` … table geometry blocks.
- `*Model_Space`, `*Paper_Space`, `*Paper_Space0…` — layout block records of the two spaces.
- `*E1` … anonymous non-constant attribute blocks.

`(tblsearch "BLOCK" "SYM")` → block definition DXF; `(tblnext "BLOCK" T)` iterates; `(ssget "_X" '((0 . "INSERT") (2 . "SYM")))`
finds all references; `(command "_.BEDIT" "SYM")` opens the Block Editor (GUI only).

### Proxy / custom objects

`ACAD_PROXY_ENTITY` appears when a drawing contains objects from a vertical product or an ARX/object enabler not
installed (Civil 3D, Plant 3D, AutoCAD Architecture, third-party). Keep them (they are preserved), install the object
enabler to display/edit, and watch `PROXYGRAPHICS` (0 = not stored for other viewers, 1 = stored image) and
`PROXYSHOW` (0/1/2).

### Dump it yourself

`scripts/examples/dump_entity_dxf.lsp` creates one of each entity and writes `entget` lists to a file; run headless:
`python scripts/run_console.py --lsp scripts/examples/dump_entity_dxf.lsp --cmd DUMPS`.
