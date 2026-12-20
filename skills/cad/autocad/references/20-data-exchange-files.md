# Data Exchange: DWG, DXF, DXB, Export/Import, OLE, Data Extraction, Data Links, eTransmit

How AutoCAD 2026 drawings move between programs and people: drawing files and their versions, DXF structure and group codes, `entget`, translators, OLE, attribute extraction, Excel data links, eTransmit packaging, and the cleanup/recovery commands that make a file safe to hand over.

## 1. Format map

| Format | Read (into drawing) | Write (out of drawing) | Notes |
|---|---|---|---|
| **DWG** | `OPEN`, `INSERT`, `XATTACH` | `SAVE`, `QSAVE`, `SAVEAS`, `WBLOCK`, `EXPORT` | native; version chosen at save |
| **DWT / DWS** | `NEW`, `QNEW`, `LAYOUT` from template | `SAVEAS` type | drawing template / CAD standards file |
| **DXF** (ASCII/binary) | `OPEN` (the `DXFIN` alias maps to OPEN), `IMPORT` | `DXFOUT`, `EXPORT` | text-tagged; see §3 |
| **DXB** | `DXBIN` | — | binary interchange; no `DXBOUT` in 2026 |
| **DWF / DWFx** | `DWFATTACH` (underlay) | `EXPORTDWF`, `EXPORTDWFX`, `PUBLISH`, `-PUBLISH`, `3DDWF` | plot-resource format, not editable geometry |
| **PDF** | `PDFATTACH` (underlay), `PDFIMPORT` (objects) | `EXPORTPDF`, `-PLOT` to DWG To PDF.pc3, `PUBLISH` | `EXPORTPDF` is the modern PDF export |
| **ACIS SAT** | `ACISIN` | `ACISOUT` | 3D solids, bodies, regions; versioned per release |
| **STL** | — | `STLOUT` (solids) | export only; import needs another tool |
| **3DS** | `3DSIN` | — | legacy 3ds Max import; no 3DS export |
| **DGN** | `DGNIMPORT` (as AutoCAD objects), `DGNATTACH` (underlay) | — | underlay has `DGNOSNAP`, `DGNLAYERS`, `DGNCLIP` |
| **IGES / STEP** | **not supported natively** | **not supported natively** | AutoCAD 2026 has no IGES/STEP translator; use Inventor/Fusion or a converter to SAT/DWG |
| **WMF** | `WMFIN` (`WMFOPTS`) | `WMFOUT` | 2D vector metafile |
| **BMP / JPG / PNG** | `IMAGEATTACH`, `-IMAGE` | `BMPOUT`, `JPGOUT`, `PNGOUT` | raster snapshot of selected objects |
| **OLE** | `INSERTOBJ`, `PASTESPEC` | `COPYLINK`, `INSERTOBJ` | embedded/linked object; see §5 |

`EXPORT` (`EXP`) and `IMPORT` (`IMP`) are dialog front-ends for the same translators; with `FILEDIA 0` they accept format and filename on the command line (both exist in the core console). For unambiguous, scriptable exchange use the dedicated command.

## 2. DWG files

### 2.1 Versions

| Release | DWG version tag | Notes |
|---|---|---|
| R14 | AC1014 | 1997; still accepted as a save format |
| 2000 | AC1015 | DXF 2000; introduced newer entity model |
| 2004 | AC1018 | DWG compression; 2004–2006 |
| 2007 | AC1021 | Unicode; DXF 2007+ is UTF-8 |
| 2010 | AC1024 | 2010–2012 |
| 2013 | AC1027 | 2013–2017; still requested by many agencies |
| 2018 | AC1032 | current; used by AutoCAD 2018–2026 (our `DXFOUT` header shows `$ACADVER AC1032`) |

- `SAVEAS` takes the format first. Verified in the 2026 core console: `(vl-cmdf "_.SAVEAS" "2018" "path.dwg")`; if the file exists it then prompts to replace. In scripts: `(setvar "FILEDIA" 0)` first.
- Set the everyday default in OPTIONS → **Open and Save** → Save format (e.g. "AutoCAD 2018 Drawing (*.dwg)"); `SAVE`/`QSAVE` then write that version.
- Older releases cannot open newer DWGs ("created by a newer version of AutoCAD"); use `DWGCONVERT` (`DWG Convert`, with a Conversion Setup) to batch-downsave a folder.
- `SAVEFIDELITY` 1 keeps annotative object fidelity when saving to 2007 and earlier; `DWGCHECK` 1/2 warns when a drawing was last saved by a non-Autodesk product; `THUMBSAVE` 1 stores the preview bitmap.

### 2.2 DWGPROPS — Drawing Properties

`DWGPROPS` (File → Drawing Properties; dialog only, no hyphen variant, absent in the console) has four tabs:

- **General** — file name, type, location, size, MS-DOS name, created/modified, opened, attributes (read-only).
- **Summary** — Title, Subject, Author, Keywords, Comments, Hyperlink base, Last saved by, Revision number. Stored in the drawing and travel with it.
- **Custom** — Name/Value pairs (e.g. `Project`, `Sheet`, `DesignedBy`). Fields and DATAEXTRACTION can read them (`%<\AcVar CustomDP.Project>`), and the Data Extraction wizard exposes them as properties.
- **Statistics** — created/modified dates, last saved by, revision, total editing time (`TDINDWG`, `TDCREATE`, `TDUPDATE`, `TDUSRTIMER`; `TIME` prints them, `EDITTIME` is the Express tool).

### 2.3 Saving, autosave, backup and lock files

| Item | Controlled by | Where / how |
|---|---|---|
| Automatic save | `SAVETIME` (default 10 min; 0 = off) | `SAVEFILEPATH` (default `%TEMP%`); file name reported by `SAVEFILE` (e.g. `Drawing1_1_1234.sv$`) |
| Backup copy | `ISAVEBAK` 1 (Options → Open and Save → Always create backup copy) | `<name>.bak` = the previous saved version, next to the DWG |
| Incremental save threshold | `ISAVEPERCENT` 50 | full save forced when wasted space exceeds the percentage |
| Lock files | automatic | `<name>.dwl` while the drawing is open (contains user/host/time); `<name>.dwl2` for a second editing session/partial load |
| Save command behaviour | `QSAVE` saves in place; `SAVE` always asks for a name; `SAVEAS` copies and makes the copy current | `QUIT`/`CLOSE` prompt when modified (answer `N` to discard, `Y` to save) |

**Painless recovery**: a `.bak` is a complete DWG — copy it, change the extension to `.dwg`, open. An `.sv$` autosave can be copied and renamed to `.dwg` the same way, or opened with `RECOVER`. After a crash, `DRAWINGRECOVERY` (`DRM`, Drawing Recovery Manager) lists recoverable drawings and their autosave/backup files; `RECOVERAUTO` 0/1/2 and `RECOVERYMODE` control whether recovery runs automatically. Delete stale `.dwl` files only after confirming no AutoCAD process has the drawing open (`WHOHAS` shows who holds it).

### 2.4 Sharing a drawing cleanly

- `WBLOCK` (`W`, `-WBLOCK`): exports objects or a block definition to a new DWG (prompts: objects / block / entire drawing, base point, select objects, file name). Use it to hand over a single sheet without the rest of the model.
- `XREF` (`XR`, `-XREF`), `XATTACH` (`XA`): attach other DWGs; `XBIND` (`XB`) and `BIND` pull xref-dependent layers/blocks/styles in; `-XREF B` binds entire xref sets from a script.
- `PURGE` / `-PURGE` (below) then `AUDIT`, then `ETRANSMIT` (§8) is the standard hand-over sequence.

## 3. DXF — Drawing Interchange File

### 3.1 Writing DXF

`DXFOUT` prompts (verified in the 2026 core console, metric template, empty drawing):

```
Command: DXFOUT
Enter DXF file name <...\acadiso.dxf>: C:/work/probe_dxf.dxf

Current DXF settings: Precision= 16 Format= ASCII Preview= No Version= 2018

Enter decimal places of accuracy (0 to 16) or [Binary/select Objects/Preview/Version] <16>: 16
```

- Options: `Binary` writes binary DXF; `select Objects` exports only a selection set; `Preview` includes preview images; `Version` picks the DXF version (default 2018; use an older one for legacy consumers).
- Precision is decimal digits for reals — 16 is exact but bloats: that empty metric drawing produced **12,212 lines / 118,825 bytes**. Use 6–8 for most hand-offs.
- Output sections, in order (verified): `HEADER`, `CLASSES`, `TABLES`, `BLOCKS`, `ENTITIES`, `OBJECTS`, `ACDSDATA`, then `EOF`.
- `HEADER` carries `$ACADVER` (`AC1032`), `$DWGCODEPAGE`, `$EXTMIN`/`$EXTMAX`, `$LIMMIN`/`$LIMMAX`, `$LTSCALE`, `$TEXTSIZE`, `$TEXTSTYLE`, `$CLAYER`, `$CELTYPE`, `$CECOLOR`, `$DIMSTYLE`, `$INSUNITS`, `$MEASUREMENT`; `TABLES` holds VPORT, LTYPE, LAYER, STYLE, VIEW, UCS, APPID, DIMSTYLE, BLOCK_RECORD records; `OBJECTS` holds dictionaries and layouts; `ACDSDATA` is the 2013+ section (thumbnail/Activity Insights data) older readers ignore.
- `TABLES` records look like entget records: e.g. a LAYER record `(0 . "LAYER") (2 . "0") (70 . 0) (62 . 7) (6 . "Continuous")` (from our `out/entity_dxf_dump.txt`).

### 3.2 Reading DXF

`OPEN` reads ASCII or binary DXF and loads it as a new drawing (the alias `DXFIN` points to `OPEN` in 2026 — there is no separate `DXFIN` command; `IMPORT` also lists DXF). DXF is not "inserted" — to add DXF geometry to an existing drawing, open the DXF and use `COPYBASE`/`PASTECLIP`, `INSERT`, or `WBLOCK` it to DWG first. A DXF drawn by another program is safest when saved as a 2013–2018 ASCII DXF with full headers; stripped "entities only" DXF files often arrive without layer tables, handles or blocks and fail or open strangely.

### 3.3 Common DXF group codes

| Code | Meaning |
|---|---|
| `-1` | entity name (entget only — never in a DXF file) |
| `0` | entity/record type: `LINE`, `LWPOLYLINE`, `CIRCLE`, `ARC`, `INSERT`, `HATCH`, `SECTION`, `ENDSEC`, `EOF`, `TABLE`, `DICTIONARY`… |
| `5` | handle (hex string, unique per entity — `"2CC"` etc.) |
| `330` | owner/soft-pointer handle (parent block record, dictionary, owner object) |
| `360` | hard-pointer handle (e.g. xdictionary) |
| `100` | subclass marker: `AcDbEntity`, `AcDbLine`, `AcDbCircle`, `AcDbArc`, `AcDbPolyline`, `AcDbMText`, `AcDbHatch`, `AcDbDimension`, `AcDbAlignedDimension`, `AcDbRotatedDimension`, `AcDbSymbolTableRecord`… (each entity is described by a chain of these) |
| `8` | layer name |
| `6` | linetype name (`"ByLayer"` or a loaded name) |
| `62` | colour as ACI index, `256` = ByLayer, `0` = ByBlock, negative = layer off |
| `420` | 24-bit true colour (e.g. `16711680` = red); `430` = colour name string |
| `370` | lineweight in 1/100 mm; `-1` = ByLayer, `-2` = ByBlock, `-3` = default |
| `48` | linetype scale (`CELTSCALE`/object) |
| `67` | 0/absent = model space, `1` = paper space |
| `410` | layout tab name (`"Model"`, `"Layout1"`) |
| `10`, `11`, `12`, `13` | primary points: start point, end point, centre, insertion point, vertex (each followed by `20`/`30` X/Y/Z components; in LWPOLYLINE `10` is a 2D vertex with paired `20`) |
| `38` | elevation; `39` thickness; `210` extrusion direction (default 0,0,1) |
| `40` | radius, text height, row height, annotation scale… (context-dependent) |
| `41`, `42`, `43` | X scale / bulge / width / column width, Y scale, Z scale or text width as context dictates |
| `50`, `51` | angles (degrees): rotation, start/end angle of arc; `52` = hatch pattern angle |
| `70` | flags: closed polyline (`1`), dimension kind, text flags, table flags… |
| `90` | vertex count (LWPOLYLINE), hatch boundary path flag, etc. |
| `2` | name: block name, dimstyle/linetype/style, `*D1` for anonymous dimension blocks, hatch pattern name |
| `3` | file name (STYLE big font/primary font, XREF path) or extra text chunks |
| `1` | text string / attribute value / XDATA string |
| `7` | text style name (TEXT/MTEXT/DIMENSION) |

Verified examples (`entget`, `out/entity_dxf_dump.txt`): a LINE is `((-1 . <Entity name>) (0 . "LINE") (330 . <owner>) (5 . "2CC") (100 . "AcDbEntity") (67 . 0) (410 . "Model") (8 . "0") (100 . "AcDbLine") (10 0.0 0.0 0.0) (11 100.0 0.0 0.0) (210 0.0 0.0 1.0))`; a closed 3-vertex LWPOLYLINE adds `(100 . "AcDbPolyline") (90 . 3) (70 . 1) (43 . 0.0) (38 . 0.0) (39 . 0.0)` with each vertex `(10 x y) (40 . 0.0) (41 . 0.0) (42 . bulge)`; a CIRCLE is `(100 . "AcDbCircle") (10 200.0 0.0 0.0) (40 . 25.0)`; an ARC adds `(100 . "AcDbArc") (50 . 0.0) (51 . 1.5708)`; a HATCH carries `(2 . "ANSI31") (70 . 0) (71 . 1) (91 . 1)` and pattern data; a DIMENSION has `(2 . "*D1")`, `(3 . "ISO-25")`, `(42 . 100.0)` measurement and the `AcDbAlignedDimension`/`AcDbRotatedDimension` subclasses.

### 3.4 `entget` in practice

```lisp
(setq e (car (entsel "\nSelect a line: ")))
(setq d (entget e))                       ; association list, group code . value
(cdr (assoc 0 d))                         ; "LINE"
(cdr (assoc 8 d))                         ; layer name
(cdr (assoc 10 d))                        ; (0.0 0.0 0.0) start point
(cdr (assoc 11 d))                        ; (100.0 0.0 0.0) end point
(cdr (assoc 5 d))                         ; handle string
(entmod (subst (cons 8 "WALLS") (assoc 8 d) d))   ; change layer and commit
(entmake '((0 . "LINE") (8 . "0") (10 0.0 0.0 0.0) (11 50.0 0.0 0.0)))  ; new entity
```

- `entget` returns the entity's DXF record as an association list; `-1` is the entity name, `330` the owner. The `-1` entry exists only in LISP, not in DXF files.
- `assoc` finds the first match; for repeated codes (LWPOLYLINE vertices, SPLINE knots, HATCH boundary points) walk the list with `foreach` or use `(vl-remove-if-not)`; `entmod` modifies, `entmake` creates, `entdel` deletes, `entnext` walks the database, `ssget "X"` filters by code (e.g. `'((0 . "LINE")(8 . "WALLS"))`).
- For heavy rewrites of complex objects (HATCH, MPOLYGON, ACAD_TABLE), the COM/ActiveX methods or `entmod` on the whole list work more reliably than editing sub-lists.

### 3.5 DXB and binary DXF

`DXBIN` (FILEDIA 0) imports a DXB (drawing interchange binary) — a compact binary encoding used by plot/pen and older fax-like exchanges. `DXFOUT` → `Binary` writes binary **DXF**, which `OPEN` reads like ASCII DXF. AutoCAD 2026 has no `DXBOUT`; the DXB importer is legacy, and both binary forms are opaque to text tools — prefer ASCII DXF for anything you must inspect.

## 4. Translators — SAT, STL, 3DS, DGN, PDF, DWF, WMF, raster

| Command | Direction | Prompt / options |
|---|---|---|
| `ACISOUT` | solids → `.sat` | FILEDIA 0; select solids → file name; version follows the release |
| `ACISIN` | `.sat` → 3D solid/body/region | FILEDIA 0; file name; objects arrive as un-named `3DSOLID`/`BODY`/`REGION` |
| `STLOUT` | solid → `.stl` | FILEDIA 0; select one solid → file name → binary or ASCII STL |
| `3DSIN` | `.3ds` → blocks/objects | legacy 3ds Max import; materials map to basic materials |
| `DGNIMPORT` | MicroStation `.dgn` → AutoCAD objects | one-time translation; layer/level mapping options |
| `DGNATTACH` | `.dgn` underlay | `DGNCLIP`, `DGNLAYERS`, `DGNOSNAP`; frames via `DGNFRAME` |
| `PDFIMPORT` | PDF page → AutoCAD objects | vector geometry, and SHX text recognition via `PDFSHX`/`PDFSHXTEXT`, images; `PDFIMPORTLAYERS`, `PDFIMPORTMODE` |
| `PDFATTACH` | PDF underlay | `PDFCLIP`, `PDFLAYERS`, `PDFOSNAP`, `PDFSHX`; frame `PDFFRAME` |
| `EXPORTDWF` / `EXPORTDWFX` | DWF/DWFx | dialog; `-PLOT`/`PUBLISH` can also target DWF |
| `DWFATTACH` | DWF/DWFx underlay | `DWFCLIP`, `DWFLAYERS`, `DWFOSNAP`; frame `DWFFRAME` |
| `WMFOUT` / `WMFIN` | 2D metafile | `WMFOPTS` sets WMFIN options; FILEDIA 0 |
| `BMPOUT`, `JPGOUT`, `PNGOUT` | selected objects → raster | FILEDIA 0; selection then file name |

Gotchas: SAT is version-sensitive; STL is unitless — the consumer must know whether the drawing is mm or inches; `STLOUT` needs a true solid, not a mesh or surface; `PDFIMPORT` gives polylines and approximated text, not editable dimensions; `PDFOSNAP` only snaps to vector content in vector PDFs. `3DSIN` is import-only. IGES/STEP: no native translator — convert to SAT/DWG elsewhere.

## 5. OLE — embedded and linked objects

| Command / sysvar | Purpose |
|---|---|
| `INSERTOBJ` (`IO`) | "Insert Object" dialog: **Create New** (choose an application/type, e.g. Excel Worksheet, Word Document, Bitmap Image) or **Create from File** with **Link** checkbox; embeds or links the object at a pick point or by its defaults |
| `PASTESPEC` | Paste Special: choose the format — AutoCAD Entities, Picture (metafile), Bitmap, OLE object, Text, Unicode Text, Excel Worksheet |
| `COPYLINK` | copies the current AutoCAD view to the clipboard so it can be pasted (linked) into Word/Excel/PowerPoint |
| `OLELINKS` | OLE Links dialog: Update Now, Open Source, Change Source, Break Link, AutoCAD Links/Other Links tabs |
| `OLEOPEN` | opens the OLE object in its source application |
| `OLESCALE` | OLE Properties dialog: size/scale, text size, `OLEHIDE`, plot quality |
| `OLEHIDE` | 0 = displayed and plotted in model and paper space; 1 = paper space only; 2 = model space only; 3 = not displayed or plotted |
| `OLEFRAME`, `OLEQUALITY` (0–3), `MSOLESCALE`, `OLESTARTUP` | frame visibility, plot quality, model-space scale, start-up display |

- **Embedded** objects store their data in the DWG (bigger file, always available). **Linked** objects store a path and refresh from the source file (smaller file, breaks if the file moves).
- OLE is a raster/vector picture inside the drawing: it is not selectable geometry, does not snap, and plots with the OLE plot quality (`OLEQUALITY`: 0 line art … 3 high graphics; higher = slower). Use `PASTESPEC` → AutoCAD Entities when the content must be editable linework.
- If an OLE object vanishes from plots, check `OLEHIDE` (not 3, right space), the OLE frame, and whether the source application is installed (rendering is done through the OLE server; without it you get a placeholder box).

## 6. Attribute data — DATAEXTRACTION and ATTEXT

### 6.1 DATAEXTRACTION (`DX`) wizard

`DATAEXTRACTION` opens the Data Extraction wizard. It is not scriptable (absent from the core console) and it replaced `ATTEXT` for modern workflows. `DX` is its alias — **`DXEXTRACT` is not an AutoCAD command**; if a script says `DXEXTRACT`, it means `DATAEXTRACTION`.

Wizard pages (8):

1. **Begin** — create a new data extraction (`.dxe`) or edit an existing one.
2. **Save Data Extraction As** — choose the `.dxe` file that stores the source drawings, object selection, selected properties and table format; reuse it later to update the table.
3. **Define Data Source** — current drawing, "Select objects in the current drawing", or add drawing files/folders; **Settings** controls which object types and blocks are scanned (including nested blocks and block counts).
4. **Select Objects** — tick the blocks/objects to include; right-click to check/uncheck all.
5. **Select Properties** — per category: attributes of each block, dynamic block properties, general properties (Layer, Colour, Linetype…), and custom drawing properties; reorder, rename column headers, add formula columns.
6. **Refine Data** — sort, filter, merge rows with identical values, hide columns, format numbers.
7. **Choose Output** — insert a table into the drawing (name it / pick a table style), output to an external file (`.xls`, `.csv`, `.mdb`, `.txt`), or both.
8. **Finish** — completes, places the table, and lets you save the extraction.

Maintaining an extraction: right-click the table → **Data Extraction → Update Table** (or re-run `DATAEXTRACTION` → Edit an existing `.dxe` → Finish); the `.dxe` must be kept next to the drawing or its relative path preserved.

### 6.2 ATTEXT / `-ATTEXT` (legacy, still works)

`ATTEXT` extracts block attribute values (not arbitrary object properties) using a **template file**. In the 2026 core console (verified):

```
Command: ATTEXT
Enter extraction type or enable object selection [Cdf/Sdf/Dxf/Objects] <C>: C
Enter template file name <...\att_template.txt>: C:/work/att_template.txt
Enter extract file name <...>: C:/work/att_out.txt
1 records in extract file.
```

- Formats: **Cdf** (comma-delimited), **Sdf** (space-delimited), **Dxf** (writes a DXF containing the extracted data), or `Objects` to switch to object selection.
- Template file: plain ASCII, one field per line — **field name, type (`C` or `N`), field width, decimal places** (the numeric suffix is `width` then `decimals`, e.g. `C010000` = character, width 10, 0 decimals; `N003000` = number, width 3, 0 decimals). Field names are either attribute tags or the special block fields `BL:NAME`, `BL:NUMBER`, `BL:LEVEL`, `BL:X`, `BL:Y`, `BL:Z`, `BL:ROT`, `BL:XSCALE`, `BL:YSCALE`, `BL:ZSCALE`, `BL:LAYER`.
- A template used in our probe:

```
BL:NAME   C010000
BL:NUMBER N003000
TAG1      C012000
```

  produced the CDF line `'B1', 1,'VAL1'` from one drawn block reference built with entmake (INSERT `B1` with ATTRIB `TAG1` = `VAL1`).
- A template with only `BL:` fields fails with `** No Attribute fields specified.` (verified) — at least one real attribute tag must be listed.
- Output order follows the template; CDF wraps text fields in quotes and inserts commas; SDF pads to field width; missing attributes come out empty/0.
- Express Tools alternatives: `ATTOUT` (extract attributes to a tab- or comma-delimited file) and `ATTIN` (write values from such a file back into block references) — good for bulk edits in Excel.

## 7. DATALINK — live tables from Excel/CSV

`DATALINK` (`DL`) opens the Data Link Manager: **Create a new Excel Data Link** → pick a `.xls`/`.xlsx` file, a named range or a sheet/cell range (e.g. `A1:F30`), and whether to link to the whole sheet, a range, or an Excel table; then choose "Use path of the data link" (full or relative path).

- `TABLE` → **From a data link** (option in the Insert Table dialog) builds a table object bound to that link; `TABLESTYLE` controls its look. The table remembers the link and can be refreshed.
- `DATALINKUPDATE` (`DLU`) prompts to **Update data links** (read Excel → drawing) or **Write data links** (push table edits back to the source, if allowed); can apply to all links.
- The link is stored in the drawing as a data link object (named, with a URL/path). Relative paths survive moving the whole folder; absolute paths break on another machine. Right-click a linked table → **Data Links → Edit/Update/Remove**.
- CSV and TXT files work too (first row/column mapping is simpler); `.xlsx` links use OLE DB and generally need Excel or the Access Database Engine installed; `.xls` links are the most fragile on 64-bit systems without drivers.
- Use DATALINK for tables that must track a spreadsheet; use DATAEXTRACTION when the source of truth is the drawing; use OLE only when you need a picture of the sheet.

## 8. ETRANSMIT — packaging a drawing set

`ETRANSMIT` (File → Send → eTransmit; dialog only, not scriptable) creates a **transmittal set**: a ZIP containing the drawing and everything it depends on, plus a transmittal report.

- **Create Transmittal** dialog: tree of the current drawing, its xrefs, fonts, plot styles, images, underlays, data links and standards files; the **Files Table** tab lists the same as a flat table; **Add File…** appends more drawings; clear the checkbox to exclude an item; **Enter Notes** adds a message to the report.
- **Transmittal Setups…** → New/Modify: file format (DWG version or DXF), maintain visual fidelity for annotative objects, transmittal file name (prompt at run time or fixed) and location, **path options** (use organized folder structure / place all files in one folder / keep files and folders as is), **actions** (send e-mail with transmittal, set default plotter to "none", bind external references, prompt for password, purge drawings), **include options** (fonts, textures from materials, files from data links, photometric web files, unloaded file references).
- Output: `<drawing>.zip` (or a folder) plus `<drawing>_transmittal.txt` (report listing every file, its source path, and notes). The zip is the one file you email.
- Verify the package the way the recipient will: extract it to a clean folder, open the DWG there, check `XREF` (no "Not Found"), missing-font prompts, and that fonts/plot styles you use were included. `ETRANSMIT` packages; `PUBLISH`/`-PUBLISH` (DSD file) and `AUTOPUBLISH` batch-print instead.

## 9. Cleanup, audit, recovery and comparison commands

| Command | What it does / key options |
|---|---|
| `PURGE` | dialog: tree of unused named items; checkboxes "Purge Nested Items", "Orphaned Data", "Zero-length geometry", "Empty text objects" |
| `-PURGE` | command line. Verified 2026 prompt chain: `Enter type of unused objects to purge [Blocks/DEtailviewstyles/Dimstyles/Groups/LAyers/LTypes/MAterials/MUltileaderstyles/Plotstyles/SHapes/textSTyles/Mlinestyles/SEctionviewstyles/Tablestyles/Visualstyles/Regapps/Zero-length geometry/Empty text objects/Orphaned data/All]: All` → `Enter name(s) to purge <*>: *` → `Verify each name to be purged? [Yes/No] <Y>: No`. Header line shows current toggles: `Nested items = Off  Orphaned data = Off` |
| `AUDIT` | `Fix any errors detected? [Yes/No] <N>: Y`; prints passes and ends `Total errors found 0 fixed 0`, `Erased 0 objects` (verified); `AUDITCTL` 1 writes an `.adt` report |
| `RECOVER` | opens and repairs a damaged DWG (file dialog in GUI; works in the console); `RECOVERALL` also repairs attached xrefs |
| `DRAWINGRECOVERY` (`DRM`) | Drawing Recovery Manager: lists backup/autosave candidates after a crash |
| `OVERKILL` | deletes duplicate/overlapping objects (tolerance, ignore object properties, combine collinear, etc.); run on copies — it changes geometry |
| `DWGCOMPARE` / `COMPARE` | compares two drawings, marks differences with revision-cloud-style coloured overlays, and lets you import a reference (`COMPAREIMPORT`), toggle it (`COMPARETOGGLEREFERENCE`), export the diff to a new drawing (`COMPAREEXPORT`), end (`COMPARECLOSE`) |
| `DWGCONVERT` | batch converts DWG versions for a selected file set/folder with a conversion setup (optionally applying eTransmit options) |
| `WHOHAS` | shows who has a drawing open (lock owner) |
| `-XREF` / `-XBIND` / `-WBLOCK` | command-line xref list/reload/bind, symbol binding, block export (all exist in the core console) |

PURGE facts from the 2026 core console probe: on a fresh metric template, `-PURGE A * N` deleted text style `Annotative`, dimension styles `Annotative` and `Standard`, and multileader style `Annotative` ("Deleting …", "1 text style deleted."). "Purge All" can therefore remove styles a dimension or text object still uses — set `DIMSTYLE`/`TEXTSTYLE` to a style you keep (e.g. `ISO-25`) before purging. `All` does **not** include Zero-length geometry, Empty text objects or Orphaned data — run those types explicitly; unused regapps with `-PURGE R * N`; nested dependents need "Purge Nested Items" or repeated runs.

## 10. Exchange gotchas

| Symptom | Cause | Fix |
|---|---|---|
| "Drawing created by a newer version" | DWG saved by 2018+ opened in older release | resave 2013/2007 via `SAVEAS` or `DWGCONVERT` |
| DXF opens with missing layers/blocks | incomplete DXF from another program; entities-only export | export as 2013+ ASCII DXF with full headers; or open and re-`DXFOUT` from AutoCAD |
| DXF huge / slow | precision 16, preview, ACDSDATA, objects section | `DXFOUT` precision 6–8, no preview, lower version |
| `entget` change lost | `entmod` not called or read-only entity (xref-dependent, locked layer) | thaw/unlock layer; always `(entmod ...)` and check it returns the list |
| Xref shows "Unresolved" after move | absolute paths, folder moved | `-XREF R` (reload), `-XREF P` (path), consistent relative paths, ETRANSMIT |
| Linked Excel table shows `#REF!`/won't update | source renamed, columns shifted, driver missing | `DATALINK` → edit path; keep ranges stable; prefer `.csv` for universal access |
| ATTEXT "** No Attribute fields specified." | template has only `BL:` fields | add at least one attribute tag (verified) |
| ATTEXT writes nothing | no attributed blocks, wrong template widths, attribute tags wrong | check block ATTRIB tags with `LIST`; run `DATAEXTRACTION` instead |
| OLE object not plotting | `OLEHIDE`, wrong space, source app absent, plot quality | set `OLEHIDE 0`, `OLEQUALITY` high, install source app, or `PASTESPEC` as entities |
| eTransmit package missing fonts/xrefs | items unchecked in the tree; fonts not on a search path | review the tree and report; add files; re-run |
| File locked / "drawing is busy" | stale `.dwl` after crash, or another user | `WHOHAS`; confirm no process; delete `.dwl`; use Drawing Recovery Manager |
| Small "stray" extents after import | DXF/SAT brings an entity at the origin or far away | `ZOOM` `E` then `W` window, `LIST`/`PROPERTIES` the outlier, `ERASE`; check `EXTMIN`/`EXTMAX` |
