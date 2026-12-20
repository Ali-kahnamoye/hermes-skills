# Sources, Method and Limits

Where the AutoCAD 2026 reference in this skill comes from, exactly how many things were counted, what was proved by running the headless core console and what was only read from files, what the console cannot do, which products are out of scope, and what the catalogue itself says was added in 2025/2026.

## 1. Sources

| Source | Location / URL | What it supplied |
|---|---|---|
| AutoCAD 2026 install (English, R25.1) | `E:/AutoCAD 2026/` — `acad.exe`, `accoreconsole.exe` (W.60.0.0), `Support/`, `Express/`, `UserDataCache/` | Ground truth for command existence, files, templates, sysvars and probes |
| Core console command probe | `accoreconsole.exe` + `(getcname "CMD")` over the candidate list → `data/commands.tsv` `console` column | Which command names the headless engine knows (396 of 996) |
| CUIx: main | `E:/AutoCAD 2026/UserDataCache/en-us/Support/acad.CUIX` (271,218 bytes; unzipped to `data/cuix_acad/`, `cuix/`) | Ribbon tabs/panels, menus, toolbars (the CUIx also holds accelerator/double-click/mouse tables; the extracted `data/*.tsv` for those are not populated yet) |
| CUIx: Express | `E:/AutoCAD 2026/UserDataCache/Support/acetmain.cuix` (14,571 bytes) | Express ribbon panels (8), 66 menu macros, Express pop menu |
| Express loader files | `E:/AutoCAD 2026/Support/en-us/acetmain.mnl`, `E:/AutoCAD 2026/Express/acetauto.lsp`, `Express/*.lsp` | Loading chain, 95 autoload entries, extra commands not in the catalogue |
| acad.pgp / acad.lin / acad.pat | `E:/AutoCAD 2026/UserDataCache/en-us/Support/` — `acad.pgp` (15,934 b), `acad.lin` (5,478 b), `acad.pat` (16,177 b), `acadiso.lin` (6,968 b), `acadiso.pat` (17,357 b) | 412 aliases, 45/59 linetypes, 72/83 hatch patterns |
| Templates | `E:/AutoCAD 2026/UserDataCache/en-us/Template/` (18 entries in `data/templates.txt`), `acadiso.dwt`, `acad.dwt` | Default units, limits, dimstyles, layer/linetype state |
| 74mph — AutoCAD Commands List (2000 to 2026) | https://www.74mph.com/faq/FAQ00065.html (cached; page says "Last updated: September 25, 2026") | Independent scriptability ratings (YES/HYPHEN/NO), hyphen variants, removed-command dates; 403 commands: 252 YES, 39 HYPHEN, 79 dialog-only, 33 removed; confirms `EXPRESSTOOLS` = YES, 2025/2026 additions and `DETECT`→`BDETECT` rename |
| 74mph — AutoCAD System Variables List | https://www.74mph.com/faq/FAQ00066.html (cached; "Last updated: September 25, 2026") | Independent sysvar descriptions/ratings: 359 variables (9 KEY, 289 SET, 57 READ, 4 removed); descriptions merged into `data/sysvars.tsv` (332 of 1038 rows have text) |
| 74mph — 2026 pages | Same cache files, sections "Added AutoCAD 2025" / "Added AutoCAD 2026" | Cross-check only for the 2025/2026 rows reproduced in §11 |
| Archive.org — book search | https://archive.org/advancedsearch.php?q=title%3A%28autocad%29+AND+%28format%3Apdf+OR+format%3A%22Text+PDF%22%29 (cached JSON, 1,069 hits, 25 returned, sorted by downloads) | Book identifiers in §1.1 |
| Archive.org — Mastering AutoCAD 2010 | https://archive.org/metadata/MasteringAutocad2010 ; text `https://archive.org/download/MasteringAutocad2010/MasteringAutocad2010AndAutocadLt2010_djvu.txt` (cached as `cache/books/mastering2010.txt`) | Chapter 26 "Using the Express Tools" (panel-by-panel descriptions, loading, LT note), general command behaviour, "AutoCAD only" markers |
| Archive.org — AutoCAD Beginners Guide 2D/3D | identifier `autocad-beginners-guide-2d-and-3d-drawings-pdf`; `..._djvu.txt` cached as `cache/books/beginners_2d_3d.txt` | 2D→3D instruction sequence and basic command usage |
| Archive.org — AutoCAD 2000 User's Guide | identifier `manualzilla-id-6884126`; `..._djvu.txt` cached as `cache/books/userguide2000.txt` | Historical command descriptions (baseline for "what changed") |
| Archive.org — AutoCAD 2015 Essentials metadata | https://archive.org/metadata/autocad2015autoc0000onst | Metadata only (not downloaded); cited for LT-vs-full context, not quoted |
| Wikipedia — AutoCAD | https://en.wikipedia.org/wiki/AutoCAD (cached `cache/wikipedia_autocad.txt`) | History, variants (LT, Mobile/Web, Student), vertical products, file formats, platform table, LT capability differences, AutoLISP/ARX/.NET/VBA list |

Access limits on this host: `help.autodesk.com` / `autodesk.com` return 403, DuckDuckGo/Bing HTML result pages were flaky, and the keyed web-search API returned 403 during this build. Live verification of 2026 marketing claims ("what's new") therefore rests on `data/commands.tsv`/`commands.json` and the cached 74mph pages, not on Autodesk's own release notes. Do not treat any statement in this skill that is labelled "not verified" as confirmed.

### 1.1 Archive.org search result (the "books list")

Query: `title:(autocad) AND (format:pdf OR format:"Text PDF")`, sorted by downloads, 25 rows returned (of 1,069). `—` = no year in the result. Rows marked **read** were downloaded and used.

| Identifier | Title | Year | Downloads | Used |
|---|---|---|---|---|
| `autocad-beginners-guide-2d-and-3d-drawings-pdf` | autocad-beginners-guide-2d-and-3d-drawings-pdf _ Kendrol Philips | — | 7,482 | **read** (`beginners_2d_3d.txt`) |
| `MasteringAutocad2010` | Mastering AutoCAD 2010 | — | 5,578 | **read** (`mastering2010.txt`, Ch. 26) |
| `siencerooms.com_20130707` | autocad | — | 3,777 | no |
| `AutocadCivil3d2011_201709` | Autocad Civil 3d 2011 | — | 2,872 | no (vertical product) |
| `2016CursoPracticoDeAutoCAD` | Diseño asistido por ordenador: curso práctico de AutoCAD | 2016 | 2,844 | no |
| `AutoCAD_LT_2005_netbks.com` | AutoCAD LT 2005 | — | 2,616 | no |
| `AutocadInUrdu` | Autocad In Urdu | — | 1,902 | no |
| `jamal6565_googlemail_9_201502` | AutoCAD MEP 2011 | — | 1,836 | no (vertical product) |
| `manualzilla-id-6884126` | Welcome to AutoCAD 2000, AutoCAD 2000 User's Guide | — | 1,309 | **read** (`userguide2000.txt`) |
| `autocad10-glossary-1990` | לכסיקון AutoCAD - גירסה 10 | 1990 | 1,293 | no |
| `computeraideddra00hall` | Computer-aided drafting for scenic and lighting designers | 1986 | 1,261 | no |
| `autocad-2000-passo-a-passo-lite` | Apostila AutoCad | — | 1,245 | no |
| `autocadfordummie0000fane` | AutoCAD for dummies | 2016 | 1,199 | no |
| `LeMetreCAODAOAvecAutocadEtudeDePrix` | Le Métré CAO DAO Avec Autocad Etude De Prix | — | 1,195 | no |
| `autocad2015autoc0000onst` | AutoCAD 2015 and AutoCAD LT 2015 essentials | 2014 | 1,188 | metadata only |
| `manualzilla-id-7140182` | Wiley AutoCAD 2008 and AutoCAD LT 2008: No Experience Required | — | 1,063 | no |
| `AUTOCAD2DBOOK` | AUTOCAD 2 D BOOK | — | 1,023 | no |
| `insideautocadcom00gesn` | Inside AutoCAD : the complete AutoCAD guide | 1990 | 999 | no |
| `manualzz-id-1184616` | Autodesk AUTOCAD ELECTRICAL - User manual | — | 882 | no (vertical product) |
| `autocadcivil3d200000chap_r0f5` | AutoCAD Civil 3D 2016 | 2015 | 879 | no (vertical product) |
| `AutocadManuelDelUsuario` | Autocad Manuel Del Usuario | — | 864 | no |
| `autocad-cybex-1988` | המדריך ל AutoCAD | 1988 | 863 | no |
| `pdfy-2JJ5CHQuzVVsL-Vi` | Ejercicios realizados en Autocad-Mariuxi Quijano.pdf | 2014 | 861 | no |
| `cadpage03` | autocad page 03 | — | 815 | no |
| `giaotrinhautocad2007_pgh` | Giáo trình AutoCAD 2007 | — | 807 | no |

## 2. Methodology

1. **Catalogue extraction.** The ribbon/menu/toolbar CUIx (`acad.CUIX`, plus `acetmain.cuix`) was unzipped and parsed into menu macros (`ID_...` → command string), ribbon panels, toolbars and pop menus (`build_data.py`, `extract_cui.py`). Macros were normalised to command names (`^C^Cburst` → `BURST`, `^C^C_.MORO` → ...) and merged into `data/commands.tsv` / `commands.json`.
2. **Descriptions.** Command descriptions were filled from the CUI tooltips, then from 74mph FAQ00065 where the CUI had none; ratings (`YES`/`HYPHEN`/`NO`), `Present (YYYY+)` statuses, hyphen variants and notes come from the same source; a `supplement.py` pass added rows the CUI parse missed (e.g. command-line `-` variants).
3. **Sysvars.** `SETVAR ? *` was run inside `accoreconsole.exe` on `acadiso.dwt` and the 1038 returned names/values were dumped; descriptions/ratings for the 74mph subset (332 rows) were merged in; the remaining 706 have name, default and readonly flag only.
4. **Console probe.** For every candidate command, LISP `(getcname "NAME")` was called in `accoreconsole.exe`; non-`nil` → `console=1`.
5. **Verification runs.** Three end-to-end workflows were scripted and executed headless (see §3); their logs and the resulting DWGs/PDF are kept under `out/` and `probe/`.
6. **This task's extra probes** (2026-12-18): `out/w26_expr.out` and `out/w26_expr2.out` — Express menu group / autoload / `getcname` checks and loading `acettxt.lsp` in the console.

## 3. Exact counts

| Item | Count | Source of the number |
|---|---|---|
| Catalogue commands | **996** (966 active + 30 removed) | `data/commands.json`: 996 in `commands`, 30 in `removed`; `data/commands.tsv` has 996 logical rows |
| Removed commands | **30** | `AMECONVERT, BACKGROUND, BLIPMODE, BROWSER, COMPILE, DBCCLOSE, DBCONNECT, DSVIEWER, FOG, GRAPHSCR, LAYOUTWIZARD, LSEDIT, LSLIB, LSNEW, MATLIB, PCINWIZARD, RENDSCR, REPLAY, RMAT, SAVEIMG, SCENE, SETUV, SHOWMAT, STATS, VBAIDE, VBALOAD, VBAMAN, VBARUN, VBASTMT, VBAUNLOAD` |
| Catalogue entries that are also system-variable names | **75** | name match against `data/sysvars.tsv` (e.g. `PDMODE`, `PDSIZE`, `OSMODE`, `LTSCALE`, `TILEMODE`, `LAYLOCKFADECTL`, `CONSTRAINTNAMEFORMAT`, plus dual-purpose `AREA`, `DIMSTYLE`) |
| Express Tools rows (category) | **64** | `data/commands.tsv` filter `category == "Express Tools"` |
| Express-flagged commands (including `NCOPY`, `TXT2MTXT`) | **66** | `data/commands.json` `express: true` |
| Commands known to `accoreconsole` (`console=1`) | **396** | `data/commands.tsv` `console` column |
| Commands not listed by the console (`console` blank) | **600** | remainder of 996 |
| System variables (core console, `acadiso.dwt`) | **1038** | `data/sysvars.tsv` |
| Sysvars with descriptions | **332** (706 without) | `description` non-empty |
| Sysvars read-only (`RO`) | **129** | `readonly` column |
| 74mph sysvar ratings (subset) | 9 KEY, 266 SET, 54 READ, 2 REM, 1 OBS (706 blank) | `script` column |
| Command aliases | **412** | `data/aliases.tsv` (from `acad.pgp`; a naive comma split of the raw file gives 423 lines including comments/duplicates) |
| Synonyms | **84** | `data/synonyms.tsv` |
| Hatch patterns | **83** `acadiso.pat` / **72** `acad.pat` | parsed `*PATTERN` lines; `data/hatch_patterns.tsv` lists the 83 ISO ones |
| Linetypes | **59** `acadiso.lin` / **45** `acad.lin` | parsed `*NAME` lines; `data/linetypes.tsv` lists the 59 ISO ones |
| Fonts | **79** | `E:/AutoCAD 2026/Fonts/` and `data/fonts.txt` |
| Plot style tables | **13** `.ctb`/`.stb` | `data/plotstyles.txt`; `UserDataCache/Plotters/Plot Styles/` |
| PC3 plotters | **11** files in `UserDataCache/Plotters/` | directory count (the earlier build note said 10; 11 `.pc3` files exist, including `Default Windows System Printer.pc3`) |
| Templates | **18** entries in `data/templates.txt` | `acadiso.dwt`, `acad.dwt`, 3D and Named-Plot-Style variants, `SheetSets/*.dwt`, `Tutorial-*.dwt` |
| Express folder files | **121** | `E:/AutoCAD 2026/Express/` |
| Express autoload entries | **95** | `Express/acetauto.lsp` |
| Express ribbon buttons / panels | **49** buttons (unique commands) on **8** panels; **17** off-ribbon Express commands | `acetmain.cuix` parse |
| Keyboard accelerators / double-click / mouse tables | data captured but not populated: `accelerators.tsv` 43 blank rows, `mouse.tsv` 15 blank rows, `doubleclick.tsv` 52 object names with empty command/macro columns | `data/accelerators.tsv`, `doubleclick.tsv`, `mouse.tsv` — a later pass was to fill these; do not quote counts from them |

## 4. Data quirks you should know about

- **`commands.tsv` has no `express` column.** Its header is `command, name, description, category, aliases, scriptable, hyphen_variant, status, notes, console`. The "express = true" flag lives in `data/commands.json`; in the TSV the express set must be filtered by `category == "Express Tools"` (64 rows). The 2 extra express-flagged commands (`NCOPY`, `TXT2MTXT`) are categorised `Modify` / `Insert - Import` but sit on the Express ribbon panel.
- **One malformed TSV record.** `MARKUPIMPORT` is split over three physical lines (line 463 has 3 fields, line 464 is empty, line 465 has 8 fields), so a naive `csv.DictReader` yields 997 rows with MARKUPIMPORT's fields shifted (`category` empty, the real description in `aliases`). Re-joining the lines gives 996 commands; use `data/commands.json` for its correct category `Collaborate - Traces`. Any count done straight from the TSV without this repair is off by one.
- **996 entries ≠ 996 pure commands.** 75 entries share a name with a system variable. Typing `PDMODE`, `OSMODE` or `LAYLOCKFADECTL` at `Command:` sets the variable (the CUI exposes them as menu macros). Roughly 921 entries are actual commands.
- **`status` is blank for 638 rows.** "Active" means "present in the 2026 CUI minus the 30 in `commands.json → removed`". `Present (2024+)`/`(2025+)`/`(2026+)`/`CHANGED` values exist only on rows covered by 74mph.
- **`console=1` is a name-registration test, not a capability test.** `(getcname)` does not know AutoLISP `c:` functions at all, so every Express LISP command shows blank even though the files are installed and loadable. Conversely `-TEXT` and `-MTEXT` are `console` blank yet were executed successfully in workflow WF1. `PLOT` is `console=1` though the cooperative dialog path is unusable headless; `-PLOT` is the verified path.
- **Express commands in the catalogue are a subset.** Scanning `Express/*.lsp` + `acetauto.lsp` finds commands absent from the 996 rows (`EXTRIM`, `TREX`, `MPEDIT`, `GATTE`, `BCOUNT`, `BSCALE`, `TSCALE`, `FASTSEL`, `SSX`, `RTEDIT`, `LMAN` ...). See `24-express-tools.md` §7. Sysvars that the CUI exposes as menu items show up as rows (e.g. `LAYLOCKFADECTL`, `CONSTRAINTNAMEFORMAT`); the classic Express Layer Manager does not (its `c:lman` defuns are commented out in the 2026 `lman.lsp`).
- **`acad.pgp` raw vs parsed.** `data/aliases.tsv` has 412 aliases; counting comma-containing lines in the file gives 423 because of commented and repeated lines. Use 412 as the canonical count.
- **`E:/AutoCAD 2026/Support/en-us/acetmain.mnl` is lowercase `en-us` on disk** while `findfile` returns `E:\AutoCAD 2026\support\en-US\acetmain.mnl` (Windows is case-insensitive).

## 5. What was verified headless — and what was not

Headless engine: `E:/AutoCAD 2026/accoreconsole.exe` (W.60.0.0), template `E:/AutoCAD 2026/UserDataCache/en-us/Template/acadiso.dwt` / `acadiso3D.dwt`, LISP scripts in `probe/`.

| Run | Log / output | Steps that returned OK | Result |
|---|---|---|---|
| WF1 — 2D drawing | `out/wf1.log` (43 `=> OK`), `probe/wf1.lsp`, `out/wf1.dwg` | `-LINETYPE` load, `-LAYER` make/colour/ltype/lweight, `RECTANG`, `OFFSET`, `LINE`, `ARC`, `CIRCLE`, `PLINE`, `ELLIPSE`, `POLYGON`, `SPLINE`, `DONUT`, `XLINE`, `POINT`, `-TEXT`, `-MTEXT`, `-HATCH` (`P ANSI31 40 0 S <ent>`), `-DIMSTYLE` save, `DIMLINEAR`, `DIMCONTINUE`, `DIMALIGNED`, `REVCLOUD` (object option), `-ATTDEF`, `-BLOCK`, `-INSERT` with attribute value, `SAVEAS 2018` | `wf1.dwg`, 28 entities |
| WF2 — layout + plot | `out/wf2.log` (11 `=> OK`), `probe/wf2.lsp`, `out/wf2.dwg`, `out/wf2_plot.pdf` | `TILEMODE 0`, `-LAYOUT _R Layout1 SHEET-A4`, `MVIEW 15,25 282,195`, `MSPACE`, `ZOOM 1/50XP`, `PSPACE`, scale check (DXF 41=170, 45=8500 → 50), paper-space `RECTANG`/`LINE`/`-TEXT`, full `-PLOT` chain to `DWG To PDF.pc3` with `monochrome.ctb`, `SAVEAS` | PDF 96,931 bytes |
| WF3 — 3D | `out/wf3.log` (18 `=> OK`), `probe/wf3.lsp`, `out/wf3.dwg` | `BOX`, `CYLINDER`, `SUBTRACT`, closed `PLINE` + `EXTRUDE`, two circles at `ELEVATION` 0/800 + `LOFT`, `LINE`+`CIRCLE`+`SWEEP`, profile + `REVOLVE`, `SLICE _XY _B`, `-VPOINT 1,-1,1`, `ZOOM E`, `MASSPROP`, `SAVEAS` | 5 solids |
| Entity/table dump | `out/entity_dxf_dump.txt` (32 KB) | `entget` dumps of LINE, LWPOLYLINE (closed + bulge), CIRCLE, ARC, ELLIPSE, SPLINE, POINT, XLINE, RAY, DONUT, SOLID, 3DFACE, 3D POLYLINE, MLINE, TEXT, MTEXT (+formatted), HATCH, REGION, DIMENSION (linear/aligned), INSERT+ATTRIB+SEQEND, 3DSOLID (BOX, CYLINDER, after UNION) and table records LAYER/LTYPE/STYLE/DIMSTYLE/UCS/VIEW/VPORT/APPID/BLOCK/MLINESTYLE/LAYOUT | DXF group codes for the reference files |
| Express probe (this task) | `out/w26_expr.out`, `out/w26_expr2.out` | `(getcname "TCOUNT")`→nil, `(getcname "CLOSEALL")`→`"_CLOSEALL"`, `(getcname "EXPRESSTOOLS")`→nil, `(menugroup "EXPRESS")`→nil, `(findfile "acetauto.lsp")`→`E:\AutoCAD 2026\Express\acetauto.lsp`, `(findfile "acetmain.mnl")`→`E:\AutoCAD 2026\support\en-US\acetmain.mnl`, `(findfile "acettxt.lsp")`→`E:\AutoCAD 2026\Express\acettxt.lsp`; `(load "…/Express/acettxt.lsp")`→OK | Express files are on the support path; menu group and LISP commands are not registered in the console |

**Not verified headless (do not claim as run):**
- Any Express Tools command's interactive behaviour (`BURST`, `TCOUNT`, `TEXTMASK`, `SUPERHATCH`, `BLOCKREPLACE`, ...): they are dialog-driven LISP; only file loading was probed.
- The GUI-only commands in §6 (`PURGE`, `UNITS`, `BEDIT`, `XATTACH`, `RENDER`, `VIEWBASE`, `LAY*` tools, `TABLE`, `DATAEXTRACTION`, `PUBLISH` dialogs, ...).
- `DIMDIAMETER`, `DIMRADIUS`, `DIMCENTER` selecting an arc/circle: the names exist in the console, but the entity-pick prompt could not be satisfied (no point-pick in console) — CONTEXT note.
- 2025/2026 features (`BSEARCH`, `BDETECT`, `EDITPRIMARY`, `-FIND`, `BCONVERT`, `IMAGEASYNCWAIT`, traces/AI palettes): presence and ratings come from `data/commands.tsv`; none was executed here.
- AutoCAD LT, AutoCAD for Mac, AutoCAD Web/Mobile and all verticals: no installation available on this host, nothing executed.
- Internet-only claims: Autodesk help pages were not reachable (403); 74mph/Wikipedia/archive.org were read from the local cache.

## 6. Headless console limits (`accoreconsole.exe`)

**General behaviour**
- No graphical pick: selecting objects by clicking does not exist. Use LISP selection sets, entity names, or `"Last"` / `L` strings at `Select objects:` prompts.
- Dialogs cannot open. Scripts must set `FILEDIA 0` and `CMDDIA 0` and use the hyphen variant (`-LAYER`, `-HATCH`, `-PLOT`, `-INSERT`, `-BLOCK`, `-WBLOCK`, `-XREF`, `-DIMSTYLE`, `-LINETYPE`, `-STYLE`, `-PURGE`...).
- `SAVEAS` asks for the format first: `(vl-cmdf "_.SAVEAS" "2018" "path.dwg")`; existing files trigger a replace prompt.
- `-HATCH` prompt chain that worked: `P <pattern> <scale> <angle> S <selection> <enter> <enter>`.
- `RAY` needs an extra Enter at the end. `-PLOT` verified sequence: `-PLOT Y <layout> "DWG To PDF.pc3" "ISO A4 (210.00 x 297.00 MM)" M L N L 1:1 0,0 Y monochrome.ctb Y N N N <file.pdf> Y Y`.
- 3D commands take 2D points for `PLINE`/`CIRCLE`; set `ELEVATION` (or use `entmake`/3D-specific commands) for Z.
- `DIMDIAMETER`/`DIMRADIUS`/`DIMCENTER` cannot complete selection of an arc/circle.
- AutoLISP, Visual LISP (`vl-cmdf`, `entget`, `entmake`, `ssget`) work; `SECURELOAD 0` and/or adding the script folder to `TRUSTEDPATHS` is needed to load local LISP files.

**Scope of the `console` column**
- 396 commands return a name from `(getcname)`; 600 do not. The flag is conservative in both directions (see §4): `-TEXT`, `-MTEXT`, `-ATTDEF`, `-BOUNDARY`, `-DIM` are blank yet usable; `PLOT` is `1` yet its dialog path is not.
- **By category, the 600 console-absent rows break down as:** Uncategorized 189 (+1 empty-category row), Express Tools 63, Object Snap Cursor Menu 18, Layers 17, Modify 15, 3D Osnap 15, Menu: File 9, Insert - Reference 8, Menu: Insert 7, Block 7, Mesh 7, Menu: Palettes 6, Section 6, Manage - Customization 5, Render - Lights 5, Annotate - Text 5, Render - Render 5, plus 30+ smaller categories (4 or fewer each: Edit Menu, Additional Resources, 3D Tools - Surfaces, Annotation Scaling, Parametric - Geometric, Surface, Annotate - Tables, Insert - Import, Insert - Data, Render, Annotation, Point Cloud - Extract, Draw, ...).
- **Layers:** 21 `LAY*` commands are absent (`LAYISO`, `LAYOFF`, `LAYFRZ`, `LAYLCK`, `LAYULK`, `LAYMCH`, `LAYMRG`, `LAYDEL`, `LAYWALK`, `LAYCUR`, `LAYMCUR`, `LAYTHW`, `LAYON`, `LAYP`, `LAYUNISO`, `LAYVPI`, `LAYERSTATE`, `LAYERSTATESAVE`, `LAYERCLOSE`, `LAYTRANS`, ...); only `LAYER` (`-LAYER`) and `LAYOUT` are present. Use `-LAYER` in scripts.
- **Render/visual style:** `RENDER`, `RENDERWIN`, `MATERIALS`, `LIGHT`, `SUNPROPERTIES`, `VISUALSTYLES`, `CAMERA`, `DISTANTLIGHT`, `POINTLIGHT`, `SPOTLIGHT`, `MATERIALASSIGN`, `MATERIALATTACH`, `MATERIALMAP` are absent; `VSCURRENT`, `3DORBIT`, `VPOINT`/`-VPOINT` (the `-VPOINT` row is blank; `-VPOINT` was used successfully in WF3) exist.
- **Dialog-only examples (console blank):** `PURGE`, `-PURGE`, `UNITS`, `-UNITS`, `BEDIT`, `REFEDIT`, `BPARAMETER`, `XATTACH`, `IMAGEATTACH`, `-IMAGE`, `ADCENTER`, `APPLOAD`, `SHEETSET`, `ETRANSMIT`, `DATAEXTRACTION`, `TABLE`, `-TABLE`, `QSELECT`, `FILTER`, `PROPERTIES`, `MATCHPROP`, `OVERKILL`, `SCALETEXT`, `JUSTIFYTEXT`, `FIND`, `-FIND`, `SPELL`, `VIEWBASE`, `ETRANSMIT`, `CUI`, `MENU`, `TOOLBAR`, `RIBBON`, `OPTIONS`, `GRAPHICSCONFIG` (absent), `ABOUT` (present as a name), `-LAYOUT` (blank, though `LAYOUT` is present), `-MTEXT`/`-TEXT` (blank but usable), `EXPRESSTOOLS`.

**GUI-only commands**
- The 63 Express Tools rows (dialogs/LISP) plus the off-ribbon Express set.
- Block Editor family (`BEDIT`, `BPARAMETER`, `BACTION`, `BVSTATE`, ...), dynamic-block authoring (`BACTION`, `BC`, `PARAMETERS`).
- Layer tools (see above), Layer Properties Manager extras (`CLASSICLAYER`, `LAYERCLOSE`).
- Reference dialogs (`XATTACH`, `IMAGEATTACH`, `-IMAGE`, `PDFATTACH` variants, `XOPEN`, `REFEDIT`).
- Rendering/visual styles, materials, lights, cameras, `VIEWBASE` drawing views from 3D models.
- Tables/data (`TABLE`, `-TABLE`, `DATAEXTRACTION`, `DATALINK`), fields UI, `FIND`/`-FIND` (2026), spell check.
- Publish/Sheet Set (`PUBLISH` name present but batch UI `-PUBLISH` absent), `SHEETSET`, `ETRANSMIT`.
- Interface commands (`CUI`, `MENU`, `RIBBON`, `TOOLBAR`, `OPTIONS`, `CLEANSCREENON` present, palettes).
- Cloud/AI/collaboration (`ACTIVITYINSIGHTS*`, `ASSISTANTOPEN`, `TRACEPALETTEOPEN`, `MARKUPIMPORT`, `PLACEBLOCK`, `PMANALYZE*`, `ONLINEAUTOCAD360`).

## 7. Out of scope: vertical products

This skill documents the AutoCAD 2026 core (the Windows install at `E:/AutoCAD 2026/`). It does **not** cover the discipline-specific verticals, which have their own command sets, objects and object enablers. Wikipedia lists them as: Advance Steel, AutoCAD Architecture (formerly Architectural Desktop), AutoCAD Electrical, AutoCAD Map 3D, AutoCAD Mechanical, AutoCAD MEP, AutoCAD Plant 3D and Autodesk Civil 3D; since AutoCAD 2019 several verticals are bundled with subscriptions as Industry-Specific Toolsets. Commands and objects that only exist after one of those is installed (AEC walls/doors, Civil 3D alignments/corridors, MEP systems, Electrical schematics, Plant piping, Mechanical generators, Map 3D GIS tools) are not in `data/commands.tsv` and must not be presented as core AutoCAD features.

## 8. AutoCAD LT differences

No LT build was available on this host; the following comes from Wikipedia's "AutoCAD LT" section and *Mastering AutoCAD 2010* Ch. 26 and is not verified against LT 2026.

| Aspect | AutoCAD (full) | AutoCAD LT |
|---|---|---|
| First release / positioning | 1982; full CAD platform | November 1993; lower-cost entry-level version (originally US$495) |
| 3D modelling, visualisation, rendering, 3D printing | Yes | Not supported (no 3D solids/rendering) |
| AutoLISP / Visual LISP | Yes | Limited: LISP customisation only since LT 2024 (Wikipedia); earlier LT had none |
| ObjectARX / .NET / VBA customisation | Yes | No |
| Express Tools (`Express/`, 66 commands) | Yes, installed by default | Not included; they rely on ARX and (mostly) LISP. The 2010 book says plainly: "If you're using LT, you can skip this chapter" |
| Sheet Set Manager, Action Recorder | Yes | Not available |
| CAD Standards management (`LAYTRANS`, DWS checking) | Yes | Not available |
| Parametric modelling | Full | Not full parametric |
| Network licensing | Yes | No (single-user) |
| Core 2D drafting, blocks, xrefs, layouts, plotting, DWF/PDF | Yes | Yes (same DWG format) |

Practical rule for LT users: everything in the core 2D command tables works unless it needs LISP/ARX or 3D; treat `EXPRESSTOOLS`, `BCOUNT`, `BURST`, `TEXTMASK`, `EXTRIM`, `FLATTEN` and all Express commands as unavailable, and check `LAYTRANS`, `SHEETSET`, `ACTRECORD` before promising them.

## 9. AutoCAD for Mac differences

Also not installed here; facts below are limited to what the cached Wikipedia article states plus clearly-labelled general knowledge.

- AutoCAD for Mac exists since 2010 and shares the DWG format, so files round-trip with Windows. Wikipedia's platform table lists AutoCAD 2026 as supporting macOS 13 and AutoCAD 2027 macOS 14 and later (Windows: 2026 on Windows 11/10 22H2+, 2027 on Windows 11 2024 Update+).
- The entire 996-command catalogue, the 66 Express commands, the `(getcname)` console flags and every workflow in §5 were produced on the **Windows** build. No Mac command set was enumerated.
- Known categories of difference (general knowledge, **not verified here**; confirm on the Mac build before promising a command): the Mac interface and command set are close to but not identical with Windows (some Windows-only commands are missing or arrive with a delay); automation is narrower (no ActiveX/VBA; .NET is limited; AutoLISP is supported); some ARX-based add-ons, the Express Tools set, Sheet Set Manager features and certain 3D/render tools have historically been absent or reduced on Mac. Treat any command in this skill as "Windows-verified" unless stated otherwise.
- AutoCAD Web and AutoCAD Mobile (formerly AutoCAD WS / AutoCAD 360) are account-based viewers/editors with a limited command set; do not assume LISP, Express Tools or full 3D there either.

## 10. What is new in 2025 and 2026 (from `data/commands.tsv` only)

The table below is the complete set of rows in `data/commands.tsv` whose `status` or `notes` mention 2025 or 2026. Nothing else is asserted about those releases; descriptions and notes are the dataset's own text.

| Command | Status in TSV | Description | Notes | Script / hyphen | Console |
|---|---|---|---|---|---|
| `BCONVERT` | Present (2025+) | Converts selected objects into a block definition | "Smart Block conversion; use -BCONVERT for command-line scripting" | HYPHEN / `-BCONVERT` | blank |
| `-BCONVERT` | Present (2025+) | Command-line version of BCONVERT | "Converts selected objects into a block without a dialog" | YES | blank |
| `DETECT` | Present (2025) | "Smart Block detection, Tech Preview in 2025, renamed BDETECT in 2026" | "Renamed to BDETECT in AutoCAD 2026" | NO | blank |
| `DETECTCLOSE` | Present (2025+) | Closes the Smart Block detection panel | — | YES | blank |
| `DETECTCONVERT` | Present (2025+) | Converts detected Smart Block candidates | — | YES | blank |
| `BSEARCH` | Present (2026+) | Identifies matching instances of an object to convert to blocks. | "Smart block conversion from selected geometry" | HYPHEN / `-BSEARCH`; aliases `BCONVERT` | blank |
| `-BSEARCH` | Present (2026+) | Converts selected entities into blocks from the command line | — | YES; alias `-BCONVERT` | blank |
| `BDETECT` | Present (2026+) | Identifies objects in the drawing that can be converted into blocks. | "Replaces and enhances the 2025 DETECT command" | NO; alias `DETECT` | blank |
| `EDITPRIMARY` | Present (2026+) | Edits the primary block definition | — | PARTIAL | blank |
| `FIND` | CHANGED, 2026 added -FIND | Finds, replaces, selects, or zooms to specified text | "Dialog only through AutoCAD 2025. AutoCAD 2026 added -FIND for command-line text find and replace, a major addition for Hurricane batch scripting." | HYPHEN / `-FIND (2026+)` | blank |
| `-FIND` | Present (2026+) | Finds and replaces text across a drawing from the command line, no dialog | "Major addition … allows text find and replace in scripts for the first time. Previous versions required the FIND dialog." | YES | blank |
| `FINDINCLUDE` | Present (2026+) | Includes objects in the Find/Replace scope | — | YES | blank |
| `FINDMATCH` | Present (2026+) | Finds objects matching the current Find criteria | — | YES | blank |
| `IMAGEASYNCWAIT` | Present (2026+) | Waits for background raster image loading to complete before proceeding | "Useful in scripts that manipulate images immediately after opening a file" | YES | blank |

Reading of the table:
- **2025 theme = Smart Blocks.** Detection (`DETECT`, `DETECTCLOSE`, `DETECTCONVERT`) and conversion (`BCONVERT`, `-BCONVERT`). `DETECT` was a 2025 tech preview and was superseded by `BDETECT` in 2026.
- **2026 theme = Smart Block refinement + scripting gaps closed.** `BDETECT`/`BSEARCH`/`-BSEARCH` replace and extend the 2025 block tools; `EDITPRIMARY` adds primary-block editing; `FIND` finally gets a command-line counterpart `-FIND` (plus `FINDINCLUDE`, `FINDMATCH` scope helpers); `IMAGEASYNCWAIT` makes image loading deterministic for scripts.
- None of the 14 rows has `console=1`; the only scriptable command-line additions are `-BCONVERT`, `-BSEARCH`, `-FIND` and the variables/scope commands marked YES (`DETECTCLOSE`, `DETECTCONVERT`, `FINDINCLUDE`, `FINDMATCH`, `IMAGEASYNCWAIT`), with `EDITPRIMARY` rated PARTIAL and `BDETECT`/`DETECT` rated NO (palette).

**Adjacent rows dated 2024+ in the same dataset (not 2025/2026):** `ACTIVITYINSIGHTSOPEN`, `ACTIVITYINSIGHTSCLOSE` (2024+, Activity Insights palette; aliases `AIOPEN`/`DWGHISTORY`), `BREPLACE`, `-BREPLACE` (2024+, block replacement with CLI), `COPYFROMTRACE` (2024+), `PLACEBLOCK` (2024+, AI placement), `PMANALYZESTART`, `PMANALYZESTOP` (2024+, Predictive Move). `ACTIVITYINSIGHTSSTARTPAGEOPEN` ("Open the Activity Insights palette on the StartPage") belongs to the same family but has no date in its Status column.

**Trace / Assistant / markup rows without a date in the dataset:** `TRACEPALETTEOPEN` ("Open the Autodesk Traces palette"), `MARKUPIMPORT` ("Import markup into a trace … converts them to AutoCAD objects like text, leaders, and revision clouds", category `Collaborate - Traces`), `MARKUP` ("Displays information about loaded markup sets and their status", alias `MSM`), `ASSISTANTOPEN` ("Open the Autodesk Assistant palette", alias `ASOPEN`). Note that `TRACE` in `data/commands.tsv` is the legacy command "Creates solid lines" — not the Traces feature. None of these four rows carries a 2025/2026 status, so they are listed here as undated catalogue rows, not as dated release additions.

## 11. Bibliography (URLs)

- 74mph, *AutoCAD Commands List (2000 to 2026)*: https://www.74mph.com/faq/FAQ00065.html (last updated 2026-09-25 per page).
- 74mph, *AutoCAD System Variables List (2000 to 2026)*: https://www.74mph.com/faq/FAQ00066.html (last updated 2026-09-25 per page).
- Wikipedia, *AutoCAD*: https://en.wikipedia.org/wiki/AutoCAD.
- Archive.org metadata: https://archive.org/metadata/MasteringAutocad2010, https://archive.org/metadata/autocad-beginners-guide-2d-and-3d-drawings-pdf, https://archive.org/metadata/manualzilla-id-6884126, https://archive.org/metadata/autocad2015autoc0000onst.
- Archive.org full text: https://archive.org/download/MasteringAutocad2010/MasteringAutocad2010AndAutocadLt2010_djvu.txt, https://archive.org/download/autocad-beginners-guide-2d-and-3d-drawings-pdf/autocad-beginners-guide-2d-and-3d-drawings-pdf_djvu.txt, https://archive.org/download/manualzilla-id-6884126/6884126_djvu.txt.
- Archive.org search: https://archive.org/advancedsearch.php?q=title%3A%28autocad%29%20AND%20%28format%3Apdf%20OR%20format%3A%22Text%20PDF%22%29&fl%5B%5D=identifier&fl%5B%5D=title&fl%5B%5D=year&fl%5B%5D=downloads&sort%5B%5D=downloads+desc&rows=25.
- Local data: `C:/ProgramData/hermes/autocad/data/commands.tsv`, `commands.json`, `sysvars.tsv`, `aliases.tsv`, `synonyms.tsv`, `hatch_patterns.tsv`, `linetypes.tsv`, `fonts.txt`, `plotstyles.txt`, `templates.txt`.
- Install paths: `E:/AutoCAD 2026/` (program), `E:/AutoCAD 2026/Express/` (121 Express files), `E:/AutoCAD 2026/UserDataCache/en-us/Support/acad.CUIX`, `E:/AutoCAD 2026/UserDataCache/Support/acetmain.cuix`, `E:/AutoCAD 2026/UserDataCache/en-us/Support/acad.pgp` / `acad.lin` / `acad.pat` / `acadiso.lin` / `acadiso.pat`, `E:/AutoCAD 2026/Support/en-us/acetmain.mnl`.
