# Express Tools (AutoCAD 2026)

Everything the AutoCAD 2026 installer ships under `E:/AutoCAD 2026/Express/` and exposes on the **Express Tools** ribbon tab: 66 catalogue commands (49 on the 8 ribbon panels, 17 off-ribbon), the extra LSP utilities that never made it into the command catalogue, the `acetmain.cuix` / `acetmain.mnl` / `acetauto.lsp` loading chain, and the layer-fading / wipeout-frame system variables that go with them.

> Scope note: Express Tools are AutoLISP + ObjectARX add-ons, not core commands. They are absent from AutoCAD LT (see `27-sources-and-limits.md`) and are **not** registered in `accoreconsole.exe`: in a 2026-12-18 probe `(getcname "TCOUNT")` and `(getcname "EXPRESSTOOLS")` returned `nil`, `(menugroup "EXPRESS")` returned `nil`, while `(findfile "acetauto.lsp")` returned `E:\AutoCAD 2026\Express\acetauto.lsp` and `(findfile "acetmain.mnl")` returned `E:\AutoCAD 2026\support\en-US\acetmain.mnl` (verified in AutoCAD 2026 core console). The Express folder is therefore on the support search path even in the console, but the menu group is not loaded there.

## 1. What is in the 2026 build

| Fact | Value | How it was established |
|---|---|---|
| Express-flagged commands in the catalogue | **66** (64 rows with category `Express Tools` in `data/commands.tsv`, plus `NCOPY` and `TXT2MTXT`, which are categorised `Modify` / `Insert - Import` but carry `express: true` in `data/commands.json`) | `commands.json` count |
| Commands with a button on the Express Tools ribbon tab | **49** across 8 panels: Blocks 9, Text 12, Modify 6, Layout 4, Draw 2, Dimension 6, Tools 7, Web 3 | parsed from `UserDataCache/Support/acetmain.cuix` |
| Express commands *not* on the ribbon (type them or use the classic Express pull-down) | **17** (see §3.9) | `PopMenuRoot.cui` inside `acetmain.cuix` |
| Files in the Express folder | 121 (58 `.lsp`, `.fas`/`.arx`/`.dll`, `.dcl` dialogs, `.lay` layer templates, `alias.exe`, `dumpshx.exe`, `brkline.dwg`) | directory listing |
| Demand-load table | 95 `(acet-autoload2 ...)` entries in `Express/acetauto.lsp` | file read |
| Ribbon/menu definition | `E:/AutoCAD 2026/UserDataCache/Support/acetmain.cuix` (partial CUIx; 8 `RibbonPanelSource` panels, 66 `MenuMacro` entries) | unzipped and parsed |
| Menu loader | `E:/AutoCAD 2026/Support/en-us/acetmain.mnl` (adds the Express pull-down left of the Window menu; checks `(menugroup "EXPRESS")`) | file read |
| Help / info command | `ACET-LOAD-EXPRESSTOOLS` ("About Express Tools", menu macro runs `(acet-load-expresstools)(acet-help ...)`) | `acetmain.cuix` |
| Console presence | 63 of 64 Express rows have `console` blank; only `CLOSEALL` reports `console=1` (it is a built-in) | `data/commands.tsv` |

## 2. Installing, loading and checking Express Tools

### 2.1 Install
Express Tools are an optional feature of the AutoCAD installer. On a normal full install the `Express` folder and `acetmain.cuix` exist and nothing else is needed. If the folder or tab is missing, re-run the AutoCAD installer / *Apps & Features → Modify → Add or Remove Features* and tick **Express Tools** (this is the procedure documented in *Mastering AutoCAD 2010*, Ch. 26; the feature layout has not changed). In the 2026 install used for this skill the feature is present:

```
E:/AutoCAD 2026/Express/                     <- 121 files, LSP/FAS/ARX/DCL
E:/AutoCAD 2026/Express/acetauto.lsp         <- autoload table (95 entries)
E:/AutoCAD 2026/Express/acetutil.arx         <- shared ARX (acettxt/acetutil*.fas support)
E:/AutoCAD 2026/Support/en-us/acetmain.mnl   <- menu loader (signed)
E:/AutoCAD 2026/UserDataCache/Support/acetmain.cuix  <- ribbon tab + Express pop menu
```

### 2.2 Loading chain
1. **CUIx (partial):** `acetmain.cuix` is loaded as a partial customization file. It defines menu group `EXPRESS`, the **Express Tools** ribbon tab and 66 menu macros (`^C^Cburst`, `^C^C_.arctext`, `^C^C_ncopy`, ...).
2. **MNL:** `acetmain.mnl` runs at load; `(acet-init-placemenu)` checks `(menugroup "EXPRESS")` and, if present, inserts `+EXPRESS.pop1` left of the Window/Help pull-down. This is why the classic "Express" menu appears only when the menu group is loaded.
3. **Autoload:** `acetauto.lsp` registers 95 `(acet-autoload2 '("<file>" "<command>" nil "<command>" 2))` entries. Typing an Express command for the first time loads its LSP/FAS file on demand (e.g. `tcase` -> `tcase.lsp`, `burst` -> `burst.lsp`, `count` -> `bcount`, `extrim` -> `extrim.lsp`, `gatte` -> `gatte.lsp`, `mpedit` -> `mpedit.lsp`).
4. **Activation command:** `EXPRESSTOOLS` — catalogue description *"Activates Express Tools if currently unavailable"* (`data/commands.tsv`, scriptable `YES`; 74mph FAQ00065 rates it `YES`). `ACET-LOAD-EXPRESSTOOLS` is the "About Express Tools" help macro.

### 2.3 Check / repair checklist
```
Command: EXPRESSTOOLS                     (activates the tools if unavailable)
Command: (menugroup "EXPRESS")            -> "EXPRESS" when the partial CUIx is loaded
Command: (findfile "acetauto.lsp")        -> "E:\\AutoCAD 2026\\Express\\acetauto.lsp"
Command: (getcname "CLOSEALL")            -> "_CLOSEALL"
```
- Tab missing but `acetauto.lsp` found: run `CUILOAD` / CUI Editor → **Partial Customization Files → Load** → pick `acetmain.cuix` (or repair the installation).
- `(findfile "acetauto.lsp")` returns `nil`: the `Express` folder is not on the support search path (Options → Files → Support File Search Path) or the feature is not installed.
- A command reports "Unknown command" the first time: the autoload entry may be missing (`acetauto.lsp` damaged) or the file was blocked by `SECURELOAD`/`TRUSTEDPATHS` — add the Express folder to Trusted Locations.

### 2.4 Scripting and console behaviour
- Express commands are **AutoLISP `c:` functions** (some wrap ARX). `(getcname "TCOUNT")` returns `nil` even when the function is loaded — `getcname` only knows built-in names, so the blank `console` column in the catalogue does **not** mean the code is missing from the console build. In a probe, `(load "E:/AutoCAD 2026/Express/acettxt.lsp")` returned OK in `accoreconsole.exe` and `getcname` still returned `nil`; interactive prompts/dialogs of the Express commands were **not** exercised in the console.
- Many Express commands open a dialog or DCL form. In a script, set `FILEDIA 0` / `CMDDIA 0` first and prefer the hyphen forms that exist in the autoload table: `-BLOCKREPLACE`, `-BLOCKTOXREF`, `-LAYOUTMERGE`, `-REDIRMODE`, `-TCASE` (command-line mode implemented in `tcase.lsp`), `-XLIST`, `-CDORDER`.
- Nothing in this list is available in AutoCAD LT (LT has no ARX and, before LT 2024, no LISP; *Mastering AutoCAD 2010*: "If you're using LT, you can skip this chapter").

## 3. Commands by ribbon panel

Descriptions in the *What it does* column are the catalogue text from `data/commands.tsv`; the *Notes* column adds behaviour read from the installed LSP/CUIX and from *Mastering AutoCAD 2010* Ch. 26 (archive.org `MasteringAutocad2010`). None of these rows has a hyphen variant recorded in the catalogue; the CLI variants noted come from `Express/acetauto.lsp`.

### 3.1 Blocks panel (9)

| Command | What it does | Notes |
|---|---|---|
| `BURST` | Explodes block and converts attributes to text | Like `EXPLODE` but each `ATTRIB` becomes plain `TEXT` with its current value instead of `ATTDEF`. Use it to hand off a drawing without losing attribute text. |
| `BLOCKREPLACE` | Replaces all inserts of one block with inserts of another | Dialog picks source and destination block; applies to the whole drawing. CLI variant `-BLOCKREPLACE` (autoload table). |
| `XLIST` | Displays properties of objects nested in blocks and external references | Pick a nested object; reports Xref/block name, layer, colour, linetype, handle. CLI variant `-XLIST`. |
| `ATTIN` | Inserts attribute information into the drawing | Reads a table file exported by `ATTOUT` and writes the values back into matching blocks (matched by handle). |
| `ATTOUT` | Extracts attribute information from the drawing | Writes block handle, block name, attribute tags and values to a tab-delimited text file. Edit in Excel, then `ATTIN`. |
| `BLOCKTOXREF` | Converts a specified block and all of its inserts to an xref | Dialog (`BLOCKTOXREF`); the block's geometry becomes an external DWG referenced by every former insert. CLI variant `-BLOCKTOXREF`. |
| `NCOPY` | Copies objects nested inside blocks and external references | Picks nested geometry one pick at a time (`^C^C_ncopy` in the CUIx); result goes to the current space/layer. Categorised `Modify` in the catalogue, `express: true`. |
| `BEXTEND` | Extends to objects nested in blocks and external references | Standard `EXTEND`, but edge objects inside a block/xref can be picked individually (`trexblk.lsp`). |
| `BTRIM` | Trims to objects nested in blocks and external references | Standard `TRIM`, cutting edges inside blocks/xrefs picked individually (`trexblk.lsp`). |

### 3.2 Text panel (12)

| Command | What it does | Notes |
|---|---|---|
| `ARCTEXT` | Creates text following a selected arc | Pick the arc first, then the dialog sets text, font, height, offset, orientation. Creates an ArcAlignedText ARX object (`axctextapp.dll`). |
| `TXTEXP` | Explodes text into polylines | Converts `TEXT`/`MTEXT`/`ATTRIB` glyph outlines to polylines (and regions for closed counters). One-way: the result is geometry, not editable text. Use for laser/CNC and for viewers without the font. |
| `TCASE` | Changes the case of selected text | Prompt `Select case [Sentence/Lower/Upper/Title/toGgle] <Upper>`. Uppercases/lowercases annotation objects. CLI variant `-TCASE`. |
| `TORIENT` | Rotates text, multiline text, and block attribute objects to new orientation | Makes text readable at an absolute or relative angle and can orient text along objects. |
| `TEXTFIT` | Fits text between specified points | Single-line `TEXT` only; stretches/compresses width factor so the text sits between two picked points. `MTEXT` is not resized. |
| `TJUST` | Justifies text created with MTEXT and ATTDEF | Changes justification without moving the text's position on the sheet. |
| `TXT2MTXT` | Combines multiple text objects into a single multiline text object | Turns rows of `TEXT` into one `MTEXT`; keeps reading order. `express: true`, category `Insert - Import`. |
| `TCOUNT` | Adds sequential numbering to text objects | Sorts by X, Y or selection order; prefix/suffix, start number and increment in the dialog. |
| `TCIRCLE` | Surrounds text or multiline text with circles, slots, or rectangles | Enclosures are drawn as polylines; options for offset and margin. |
| `RTEXT` | Inserts or edits a remote text object | Links a text object to an external text file (or DIESEL). Updates when the file changes. `RText.arx`; edit later with `RTEDIT` (autoload) or double-click. |
| `TEXTMASK` | Places a mask behind selected text | Creates a `WIPEOUT` (or solid/3DFACE) grouped to the text, with offset and layer options. Edit text and the mask follows. |
| `TEXTUNMASK` | Removes a mask from behind selected text | Removes the masking object and the group association. |

### 3.3 Modify panel (6)

| Command | What it does | Notes |
|---|---|---|
| `MOCORO` | Moves, copies, rotates, and scales objects | One command keeps the selection alive; options move/copy/rotate/scale and repeat. Command-line driven (`^C^C_.MOCORO`). |
| `MSTRETCH` | Stretches objects with multiple selection windows | Crossing/polygon windows; several stretch operations in one run. |
| `FLATTEN` | Converts 3D geometry to 2D | Projects selected objects to 2D (Z discarded), converts 3D polylines/splines; prompts `Remove hidden lines? <N>`. Use on exports from 3D/blocks before 2D drafting. |
| `CLIPIT` | Adds arc, circle, and polyline capability to XCLIP | Pick a closed curved boundary, pick the xref/block/image, then `Enter maximum allowable error distance for resolution of arc segments`; the curve is approximated by a segmented clip boundary. |
| `EXOFFSET` | Enhances OFFSET | `OFFSET` with a through point, Shift+Pick to offset several objects in one run, Ctrl+Pick to erase the source, and options for the layer of the new objects (Current or Source) (`exoffset.lsp`). |
| `SHP2BLK` | Converts from a shape definition to a block definition | Turns a compiled SHX shape into a block that can be inserted, exploded and snapped to. |

### 3.4 Layout panel (4)

| Command | What it does | Notes |
|---|---|---|
| `ALIGNSPACE` | Aligns model space objects in different viewports with each other or with objects in paper space | Two points in model space + two in paper space; rotates/pans the viewport view and reports the resulting viewport scale. Alias `ASPACE` (`aspace.lsp`). |
| `VPSYNC` | Synchronizes one or more viewports with a master viewport | Aligns/zooms the other viewports to match the master. |
| `LAYOUTMERGE` | Merges the objects from other layouts into one layout and saves corresponding views | Dialog selects source layouts and a destination; objects are copied in and named views saved. CLI variant `-LAYOUTMERGE`. |
| `VPSCALE` | Lists the scale of a selected viewport | Reports standard or custom scale (e.g. `1:50`, `0.02xp`). |

### 3.5 Draw panel (2)

| Command | What it does | Notes |
|---|---|---|
| `BREAKLINE` | Creates polylines and inserts break-line symbol | Options for block name (default break symbol from `brkline.dwg`), size, extension. Two picked points define the break; a polyline plus the block are created. |
| `SUPERHATCH` | Uses images, blocks, external references, or wipeouts as hatch patterns | Dialog: *Select Existing* (must be a block), *Block*, *Xref*, *Image*, *Wipeout*; specify the repeat area, then pick hatch areas. Creates an associative hatch from the chosen object. Image-based patterns depend on the image file being available. |

### 3.6 Dimension panel (6)

| Command | What it does | Notes |
|---|---|---|
| `QLATTACH` | Associates a leader to an annotation object | Attaches a leader (QLEADER) to a dimension/text so the two move together. |
| `QLATTACHSET` | Associates selected leaders with a likely annotation | Batch version of `QLATTACH`. |
| `QLDETACHSET` | Disassociates selected leaders from their annotation | Undoes the association. |
| `DIMREASSOC` | Re-associates dimensions | "Reset Dim Text Value" in the CUI: re-links dimensions whose text was overridden or that lost association, so they show measured values again. |
| `DIMEX` | Saves dimension styles to a file | Exports the current drawing's dimension styles (dialog, `dimsio.arx`) to a file for reuse on other machines. |
| `DIMIM` | Imports dimension styles saved to a file using DIMEX | Reads the `DIMEX` file back into the current drawing. |

### 3.7 Tools panel (7)

| Command | What it does | Notes |
|---|---|---|
| `ALIASEDIT` | Launches an editor for aliases stored in the acad.pgp file | Edits command aliases and shell commands, writes `acad.pgp`, can import a personal PGP file (`alias.exe`). Restart (or `REINIT`) to apply. |
| `XDATA` | Attaches extended object data (xdata) to an object | Dialog registers an application name and attaches string/real/integer/point/handle data to one object. |
| `XDLIST` | Lists the extended object data (xdata) attached to an object | Prints app names and values; use it to debug xdata written by `XDATA` or LISP `(entmod ...)`. |
| `SYSVDLG` | Launches an editor for system variables | Browse/search all system variables, see current values, edit them, save/restore sets (`.svf`; `defaults.svf` ships in `Express/`). |
| `EXPLAN` | Enhances PLAN | Same as `PLAN` for a chosen UCS, then automatically zooms to the centre of the extents of the selected objects so the zoom distance stays consistent (`explan.lsp`). |
| `MKLTYPE` | Creates a linetype based on selected objects | Draw the dash/dot/gap pattern at 1:1 with `LINE`/`ARC`/`PLINE`, then pick start/end and objects; dialog writes a `.lin` file. One linetype per file (append to `acadiso.lin` by hand to combine). |
| `MKSHAPE` | Creates a shape based on selected objects | Converts drawn lines/arcs into a shape definition (`.shp`) and compiles it; shapes are lightweight symbols for complex linetypes and cannot be exploded. |

### 3.8 Web panel (3)

| Command | What it does | Notes |
|---|---|---|
| `SHOWURLS` | Shows the location of embedded URL addresses | Lists hyperlinks attached to objects. |
| `CHURLS` | Modifies URL addresses | Edits the hyperlink on a selected object. |
| `REPURLS` | Replaces URL addresses with others | Find/replace across hyperlinks in the drawing. |

### 3.9 Express commands not on the ribbon (17)

These exist in the catalogue and in `PopMenuRoot.cui` (classic Express pull-down) but have no ribbon button.

| Command | What it does | Notes |
|---|---|---|
| `ACET-LOAD-EXPRESSTOOLS` | Displays Help for the AutoCAD Express Tools | Menu macro `(acet-load-expresstools)(acet-help "ACTIVATING THE AUTOCAD EXPRESS TOOLS")`. |
| `CDORDER` | Arranges draw order of objects based on colour | Reorders by colour number. CLI variant `-CDORDER`. |
| `COPYM` | Copies objects multiple times with options to repeat, divide, measure, and array | Multiple-copy with Repeat / Divide / Measure / Array modes. |
| `EDITTIME` | Tracks total active editing time in drawing | `edittime.arx`; stores elapsed editing time in the drawing. |
| `FS` | Selects objects that touch a specified object | Fast Select — picks the object plus everything touching it (`fastsel.lsp`; also `FASTSEL`). |
| `GETSEL` | Selects specific types of objects | Builds a selection set by layer and/or object type; press Enter for "all". |
| `IMAGEEDIT` | Launches an image editor application for editing a selected image | Opens the raster file with the program registered for its type (`ix_edit.lsp`). |
| `MOVEBAK` | Moves saved AutoCAD backup files to a directory | Redirects `.bak` files for the current session (`movebak.lsp`). |
| `PLT2DWG` | Imports HP-GL files into the current drawing session | HP-GL/HP-GL2 plot files become geometry (`plt2dwg.lsp`). |
| `PROPULATE` | Updates, lists, and clears drawing property information | Applies a drawing-properties template (title, subject, author, keywords, comments) to one or many drawings (`propulate.arx`). |
| `QQUIT` | Closes all drawings and exits | Offers to save each modified drawing. |
| `REDIR` | Redefines the paths in external references, images, shapes, and fonts | Replaces an old path prefix with a new one; `*` strips paths. `-REDIRMODE` / `REDIRMODE` choose the file types. |
| `REVERT` | Closes the current drawing and re-opens the original version | Discards unsaved changes (reopens the last saved DWG). |
| `RTUCS` | Changes the UCS in real time | Graphic UCS pick; companions `ACETUCS-TOP/FRONT/BOTTOM/LEFT/RIGHT/BACK`. |
| `SAVEALL` | Saves all open drawings | Files stay open. |
| `CLOSEALL` | Closes all open drawings | AutoCAD stays open. Built-in name (`getcname` -> `_CLOSEALL`); the only Express row with `console=1`. |
| `TFRAMES` | Toggles frames for images and wipeouts | Turns the display of image frames and `TEXTMASK`/`WIPEOUT` frames on or off by setting the frame variables for you (`IMAGEFRAME`, `WIPEOUTFRAME`). |

## 4. Layer tools and layer fading (`LAYLOCKFADECTL` etc.)

The 2026 Express tab has **no Layer panel** (the eight panels are Blocks, Text, Modify, Layout, Draw, Dimension, Tools, Web). Layer management left Express and lives in core commands; what remains Express-adjacent are the fading/frame settings and the old `LMAN` file.

| Variable / command | Default in `acadiso.dwt` | Meaning |
|---|---|---|
| `LAYLOCKFADECTL` | `50` | Fades objects on locked layers by this percentage (`0` = no fade). Listed *both* as a system variable (`data/sysvars.tsv`) and as a command row in `data/commands.tsv` ("Controls whether objects on locked layers are faded", `console=1`) because the CUI exposes it as a menu macro — typing it at `Command:` sets it. |
| `XDWGFADECTL` | `50` | Fades DWF/DWFx/PDF underlays. |
| `XFADECTL` | `70` | Fades references being edited in place (0–90). |
| `TRACEFADECTL` | `40` | Fades objects on inactive traces. |
| `TRACEMARKUPFADECTL` | `85` | Fades markups on traces. |
| `WIPEOUTFRAME` | `1` | 0 = hide wipeout frames, 1 = display and plot frames. `TEXTMASK` masks are wipeouts: set `0` (or run `TFRAMES`) before plotting. |
| `TFRAMES` | — | Express toggle for image/wipeout frames (see §3.9). |
| `LMAN`, `-LMAN`, `LMANMODE`, `-LMANMODE` | — | The old Express Layer Manager. `lman.lsp` is still in the Express folder, but in the 2026 file the `(defun c:lman ...)` definitions are **commented out** and there is no autoload entry — treat `LMAN` as retired. |

Core layer commands that users often look for under Express (all in `data/commands.tsv`, category `Layers`, and all with `console` blank except `LAYER`):

| Command | What it does |
|---|---|
| `LAYER` (`-LAYER`) | Manages layers and layer properties; `-LAYER` is the scriptable form (`-LAYER N name C 1 name L HIDDEN name S name ...`). |
| `LAYWALK` | Step through layers, displaying one at a time. |
| `LAYISO` / `LAYUNISO` | Isolate selected objects' layers / restore. |
| `LAYOFF` / `LAYON` / `LAYTHW` | Turn off selected object's layer / turn all on / thaw all. |
| `LAYFRZ` / `LAYLCK` / `LAYULK` | Freeze / lock / unlock the selected object's layer. |
| `LAYCUR` / `LAYMCUR` / `LAYMCH` | Move objects to current layer / set current layer from object / match layer. |
| `LAYMRG` / `LAYDEL` | Merge a layer into another / delete all objects on a layer and purge it. |
| `LAYP` (`LAYERP`) | Undo the last layer change. |
| `LAYVPI` | Freeze selected layers in all viewports except the current one. |
| `LAYERSTATE` (`LAYERSTATESAVE`) | Save/restore named layer states. |
| `LAYTRANS` | Translate layers to a CAD standard (dialog; `console` blank). |

## 5. Break, join, trim and "cookie cutter" utilities

| Need | Command | Notes |
|---|---|---|
| Draw a break line with a symbol | `BREAKLINE` | Express, Draw panel. Polyline + break-symbol block; default block `brkline.dwg`. |
| Trim everything on one side of a line/circle/arc/polyline ("cookie cutter") | `EXTRIM` | `extrim.lsp`, header: *"Extended-TRIM - cookie-cutter routine. Select a polyline, line, circle or arc and a side to trim on."* Not in the 996-row catalogue and not on the ribbon; load with `(load "EXTRIM")` or type `EXTRIM` after Express is loaded (autoload entry exists). |
| Trim and extend in one command | `TREX` | `trex.lsp`: *"Trim and Extend combined! Pick to trim and shift+pick to extend."* |
| Trim/extend to geometry nested in a block or xref | `BTRIM` / `BEXTEND` | Blocks panel. |
| Edit many polylines at once | `MPEDIT` | `mpedit.lsp`: applies the `PEDIT` options to a selection set; non-polylines are filtered out. |
| Join polylines/lines | `JOIN` (core), `PEDIT` → Join | Core `JOIN` is in the catalogue (`console=1`). Express has no separate join command in 2026; `PLJOINSUP.LSP` only supplies support functions. |
| Copy nested geometry out | `NCOPY` | Blocks panel. |
| Multiple copy with divide/measure/array | `COPYM`, `MOCORO` | Off-ribbon / Modify panel. |

## 6. Block, attribute and XDATA workflows

**ATTOUT → edit → ATTIN.** `ATTOUT` writes one line per attribute: block handle, block name, attribute tag, value (tab-delimited). Edit values in a spreadsheet, save as tab-delimited text, run `ATTIN` and pick the file; values are written back by handle, so do not renumber rows or edit the handle column.

**BURST instead of EXPLODE.** `BURST` keeps attribute values as `TEXT`; `EXPLODE` turns them back into `ATTDEF` and loses the values. Use `BURST` when the recipient does not need the block definition.

**BLOCKREPLACE / BLOCKTOXREF** are drawing-wide. `-BLOCKREPLACE` is the scripted form. `BLOCKTOXREF` needs the destination DWG to exist; every insert is replaced by an xref at the same insertion point/scale.

**XDATA.** `XDATA` attaches extended entity data to one object under an application name (registered automatically). `XDLIST` prints it. In LISP the same data is read with `(entget e '("APPNAME"))` and written with `(regapp "APPNAME")` + `(entmod (append ...))`; xdata is limited to 16 KB per object and is dropped when the object is exploded/copied in some cases — do not use it as a substitute for attributes.

**Extra block/attribute utilities shipped in the Express folder but missing from the catalogue:** `GATTE` (global attribute edit: change one tag's value across all blocks of a name), `BCOUNT` (count blocks by name, optionally writes a table), `BSCALE`/`PSBSCALE` (scale blocks/xrefs to a target size, paper-space aware). See §7.

## 7. Commands defined in Express LSP files but not in the 996-command catalogue

These are real Express commands found by scanning `Express/*.lsp` and `acetauto.lsp`; they are absent from `data/commands.tsv` because the CUI does not expose them as ribbon/menu macros. Load Express first (`EXPRESSTOOLS` or let autoload fire), then type the name.

| Command | File (`Express/`) | What it does |
|---|---|---|
| `BCOUNT` | `count.lsp` | Counts blocks (by name or selection) and optionally inserts a table. |
| `BSCALE` / `PSBSCALE` | `bscale.lsp` | Block/xref scaling utilities; `PSBSCALE` = paper-space block scale. |
| `TSCALE` / `PSTSCALE` / `TSPACEINVADERS` | `tscale.lsp` | Annotation scaling for TEXT/MTEXT/ATTDEF/ATTRIB; `TSPACEINVADERS` finds annotation that overlaps other geometry. |
| `GATTE` | `gatte.lsp` | Global attribute edit: replace a tag's value on every insert of a block. |
| `MPEDIT` | `mpedit.lsp` | `PEDIT` over a selection set of polylines. |
| `EXTRIM` | `extrim.lsp` | Cookie-cutter trim against a line/circle/arc/polyline. |
| `TREX` | `trex.lsp` | Trim/extend combined (Shift+pick to extend). |
| `FASTSEL` (`FS`), `FSMODE` | `fastsel.lsp` | Select object plus touching objects; `FSMODE` sets the relation (touch, crossing...). |
| `SSX` | `ssx.lsp` | Selection-set filter with `(A)` add / `(R)` remove, usable at any `Select objects:` prompt. |
| `RTEDIT`, `RTEXTAPP` | `rtext.lsp` | Edit an existing `RTEXT` object / manage remote-text apps. |
| `IMAGEAPP`, `IMAGEOVERLAP` | `ix_edit.lsp`, `sprhatch.lsp` | Image editor association; overlap checker used by Super Hatch. |
| `DATE` | `julian.lsp` | Inserts the date (Julian format) as text. |
| `ACADINFO`, `VARS2SCR`, `ADDVARS2SCR`, `LSPDUMP` | `acadinfo.lsp` | Dump drawing/system-variable/LISP info; `VARS2SCR` writes sysvars to a script. |
| `LSP`, `LSPSURF` | `lspdata.lsp`, `lspsurf.lsp`, `lspsurf.exe` | List loaded LISP symbols / surface inspection helpers. |
| `ETBUG`, `TFHELP` | `etbug.lsp`, `textfit.lsp` | Error reporting; `TEXTFIT` help. |
| `-TCASE`, `-XLIST`, `-CDORDER`, `-BLOCKREPLACE`, `-BLOCKTOXREF`, `-LAYOUTMERGE`, `-REDIRMODE`, `REDIRMODE` | autoload table | Command-line switches for the corresponding dialog commands. |
| `ACETUCS-TOP/FRONT/BOTTOM/LEFT/RIGHT/BACK` | `rtucs.lsp` | Preset real-time UCS views. |
| `LMAN`, `-LMAN`, `LMANMODE`, `-LMANMODE` | `lman.lsp` | Legacy Layer Manager — definitions commented out in the 2026 file (do not rely on it). |

## 8. Gotchas

- **LT and other products.** Express Tools need the AutoLISP/ARX runtime of full AutoCAD; AutoCAD LT (pre-2024 had no LISP at all) does not ship them. The Express command names in this file were read from the full AutoCAD 2026 install; they were not tested in LT or on Mac.
- **Proxy objects.** `RTEXT` (RText) and `ARCTEXT` create custom ARX objects. A viewer without the object enabler (or an older CAD) shows a proxy/bounding box; `EXPLODE`/`TXTEXP` or `-EXPORT` to DXF will not restore the original text file link.
- **Mask frames plot.** `TEXTMASK` masks are wipeouts; with `WIPEOUTFRAME=1` their frames print. Set `WIPEOUTFRAME 0` or run `TFRAMES` before plotting, or put masks on a non-plotting layer.
- **TXTEXP output size.** One line of text can become hundreds of polylines; snap/selection slow down. Keep the original text on a frozen layer.
- **FLATTEN is destructive to Z and may approximate curves.** It projects to the XY plane, converts splines/3D polylines, and asks about hidden lines; run it on a copy.
- **Super Hatch images.** An image-based pattern references the image file; if the image is moved the hatch display is affected. *Select Existing* accepts blocks only.
- **MKLTYPE/MKSHAPE write files.** `MKLTYPE` writes one `.lin` per run; `MKSHAPE` compiles `.shp` to `.shx` — keep the `.lin`/`.shp` in the support path or ship them with the drawing (otherwise the linetype falls back to continuous).
- **Dialogs in scripts.** `ALIASEDIT`, `SYSVDLG`, `XDATA`, `SUPERHATCH`, `BLOCKTOXREF`, `DIMEX`/`DIMIM`, `MKLTYPE`, `MKSHAPE` are dialog-first. Use the hyphen variants where listed, or set `FILEDIA 0` / `CMDDIA 0`; never assume a dialog command is scriptable.
- **`EXPRESSTOOLS` is not the tab.** If the tab is absent, `EXPRESSTOOLS` only activates the LISP side; the ribbon tab still needs `acetmain.cuix` loaded as a partial CUI.
- **`LAYOUTMERGE` / `ALIGNSPACE` need an active layout.** Run them from the layout tab (paper space) with the target viewport visible; `ALIGNSPACE` switches between model and paper space prompts.
- **`LAYLOCKFADECTL` is a variable, not a tool.** Setting it changes display only; it does not lock anything. Use `LAYLCK`/`-LAYER L` to lock.
