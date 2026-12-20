# Troubleshooting: Symptom → Cause → Fix for AutoCAD 2026

Field guide to the failures that stop work: command-line and script errors, hatch boundaries, text/fonts, dimensions and annotative scale, layers/linetypes/lineweights, units and insertion, xrefs and underlays, plotting, files and recovery, performance, trust and licensing, proxies. Each entry is **Symptom | Likely cause | Fix**. Start by pressing `Esc` twice, opening the text window (`F2`) to read the actual last prompt, and running `AUDIT` → `Y`.

## 1. Command line, errors and scripts

### 1.1 Error-message decoder

| Message | Meaning | Fix |
|---|---|---|
| `Unknown command "XYZ".  Press F1 for help.` | no command, alias or LISP command XYZ is loaded here | check spelling and that it exists in `data/commands.tsv`; it may not be an alias you assume (`DX` = DATAEXTRACTION; `DXEXTRACT` does not exist); Express Tools may be uninstalled (`SYSVDLG`, `ALIASEDIT`); GUI-only commands are absent in `accoreconsole` (check the `console` column) |
| `Invalid point.` (bold) | text typed at a point prompt is not a coordinate | enter `x,y` or `@dx<angle`; in scripts the previous input drifted — re-check the prompt chain. Verified in the 2026 core console: `foo` at `Specify first point:` prints `Invalid point.` and repeats the prompt |
| `Requires a point.` (bold) | a point-only prompt (no bracketed options) got a keyword or empty text | give coordinates; in a script an earlier command consumed fewer/more Enters than expected — compare with the `F2` transcript |
| `Point or option keyword required.` | at a prompt with `[options]`, the word is neither a point nor a listed keyword | type the capital letter of the option; `_` prefix for localized safety (`_C`, `_R`) |
| `Invalid option keyword.` | keyword not offered at this prompt (e.g. `-LAYER` received something that is not `N/M/S/C/L/LW/F/T/ON/OFF/...`) | read the bracket list in `F2`; `-LAYER` option letters are the capitals |
| `Command: *` after a script line | a blank line at the Command prompt **repeats the last command** | remove blank lines between commands; never use blank lines as separators |
| `error: no function definition: X` | LISP called before its file loaded, or helper missing | `APPLOAD`; defer with `S::STARTUP`; check `ACADLSPASDOC` |
| `error: bad argument type: ...` | nil/wrong-type value, often `(cdr (assoc 8 e))` on `nil` | test the entity first: `(if (and e (assoc 8 e)) ...)` |
| `; error: Function cancelled` | Esc pressed, or bad input cancelled the command | read the line above in `F2`; avoid commands that open dialogs in scripts |
| `** No Attribute fields specified.` | ATTEXT template has only `BL:` fields | add at least one attribute tag (verified) |

### 1.2 Scripts and automation

| Symptom | Cause | Fix |
|---|---|---|
| Script stops after a few lines | an unanswered prompt: dialogs on (`FILEDIA`/`CMDDIA` 1), a palette/dialog opened, or a command failed early and returned to `Command:` | set `FILEDIA 0`, `CMDDIA 0`, `ATTDIA 0`, `EXPERT 2`; use `-` variants (`-HATCH`, `-LAYER`, `-PLOT`, `-PURGE`, `-INSERT`, `-WBLOCK`, `-XREF`, `-XBIND`); find the first `Unknown command`/`Invalid` in `F2` |
| Works by hand, fails in script | aliases are not expanded for script input; localized names | full English names with `_.` (`_.LINE`, `_.-PURGE`) |
| Garbage / wrong commands executed mid-script | trailing spaces or tabs, CRLF/BOM, `REM` or `//` comments, blank lines repeating the previous command | save as plain ASCII; one input per line; comments only as `;` lines; no blank lines inside sequences |
| Input lands in the wrong prompt | guessed prompt chain | record the real chain with `accoreconsole /i file.dwg /s test.scr /l en-US` and copy it exactly; `(vl-cmdf ...)`/`(command ...)` is steadier than raw `.scr` |
| LISP file not loading | `SECURELOAD` 1/2 and file outside Trusted Locations | add the folder to Trusted Locations (or `TRUSTEDPATHS`); core console runs with `SECURELOAD` 0 but set it explicitly in scripts |
| `acad.lsp` not running on every drawing | `ACADLSPASDOC` 0 (loads once per session) | set `ACADLSPASDOC 1` (Options → System "Load acad.lsp with every drawing"); put per-drawing code in `acaddoc.lsp` |

## 2. Display, view and extents

| Symptom | Cause | Fix |
|---|---|---|
| `ZOOM` `E` shows the drawing tiny, lots of empty space | stray geometry far away: point/line/text at a bad coordinate, block with a far base point, exploded dimensions, far-off xref/image frames, corner at 1e6; `OFF` layers still count in extents (frozen do not) | `ZOOM` `E`, then `W` window on the real work; find the outlier by windowing empty space, switching all layers on, or `(ssget "X")` + `(assoc 10)` comparison; `ERASE` it; check `EXTMIN`/`EXTMAX`, `STATUS`, `LIMITS`; `-PURGE`; `AUDIT`; `XCLIP` does not shrink extents — detach or move the reference |
| Stray object can't be erased | locked/frozen layer, xref or image frame | `-LAYER T`/`U`; `XREF`; `IMAGEFRAME 0` (hides frame, not geometry); `-IMAGE`; `DRAWORDER` |
| Text appears as empty boxes or lines | `QTEXTMODE` 1 | `QTEXTMODE 0`, `REGEN` |
| Circles faceted, curves blocky | low `VIEWRES`; low `FACETRES`/`ISOLINES` | `VIEWRES` → `Y` → 1000–5000; `REGEN`; `FACETRES 1–5`, `ISOLINES 8–16`, `DISPSILH 1` |
| Changes invisible until REGEN | `REGENMODE` 0; linetype/hatch/viewport changes | `REGEN` (`RE`), `REGENALL` (`REA`); keep `REGENMODE 1` |
| Hatch covers text/linework | draw order | `DRAWORDER` (`DR`) → `F`/`B`; `HATCHTOBACK` (`HB`) |
| Viewport won't zoom or pan — view frozen | viewport **locked** (Properties → Display locked = Yes) | select the viewport border → Properties → Display locked = No; or `MVIEW` → `Lock` → `Off` → pick viewport; then `MSPACE` and zoom |
| Layout viewport empty | viewport layer frozen/off, VP-frozen layer, viewport off, empty viewport | layer state; `MVIEW` → `ON`; `MSPACE` → `ZOOM` `E`; `VPLAYER` |
| Typed coordinates land elsewhere | running osnaps override keyboard (`OSNAPCOORD` 2), UCS not World, dynamic input | `OSNAPCOORD 1`; `OSMODE 0` in scripts; `UCS` `W`; `DYNMODE 0` |
| A viewport shows no annotations | see §5 (annotative scale) and §2 layer VP freeze | `CANNOSCALE`; `OBJECTSCALE`; `ANNOALLVISIBLE` |

## 3. Hatch and boundaries

| Symptom | Cause | Fix |
|---|---|---|
| `Valid hatch boundary not found.` / `Unable to hatch the boundary` / pick point finds nothing | boundary not closed (any gap), duplicate/overlapping edges, self-intersecting polyline, pick point on a line or on an island, spline gaps, geometry far from 0,0, tiny areas, locked layer | close gaps (`PEDIT` Join, `FILLET` radius 0, `EXTEND`); `OVERKILL`; allow gaps with `HPGAPTOL` (0.1–1); pick **inside** an island; build the boundary with `BOUNDARY` (`BO` → polyline/region) and hatch it with `S`; select boundary objects with `S` instead of picking a point; move near the origin; check `HPMAXLOOPS` (1000), `HPISLANDDETECTION` |
| Hatch is solid/dense | scale too small: metric `acadiso.pat` is in mm (ANSI31 lines 3.175 mm apart at scale 1); a 1:100 plan needs ~100 | `HATCHEDIT`/Properties → Scale 20–50 for details, 50–100 for 1:100 plans; `HPSPACE` for user-defined patterns; `HPMAXLINES` guards runaway counts |
| Hatch invisible/sparse | scale too large, or imperial `acad.pat` values in a metric drawing | lower the scale; `MEASUREMENT 1` for metric drawings before hatching; list patterns with `-HATCH` `P` `?` |
| Hatch won't follow grip edits | non-associative (`HPASSOC` 0 at creation, or the boundary was not a closed object) | `HPASSOC 1`, recreate using `S` on a closed polyline/circle/ellipse/region; `HATCHEDIT` → new boundary; `HATCHSETBOUNDARY`, `HATCHGENERATEBOUNDARY` |
| Hatch only fills part of the area | island detection mode, nested boundaries, self-crossing boundary | `HATCHEDIT` → Island detection: Normal/Outer/Ignore; simplify the boundary |
| Can't select the boundary because hatch grabs it | `PICKSTYLE`: 0 = neither, 1 = groups only, 2 = associative hatch only, 3 = both (factory 1 in many templates) | `PICKSTYLE 1` or `0`; or select the boundary first, `HATCH` → `S` → Previous; or lock the hatch layer |
| Hatch prints grey/see-through or hides text | transparency/background colour, draw order | Properties → Transparency 0; `HPBACKGROUNDCOLOR None`; `HATCHTOBACK`; draw order text to front |
| `-HATCH` ignores pick points in scripts/core console | no point-pick in the core console | use `-HATCH` → `P` pattern scale angle → `S` → `<closed entity>` → Enter → Enter (verified: `P ANSI31 40 0` `S` `<entity>` `""` `""`) |

## 4. Text, fonts and styles

| Symptom | Cause | Fix |
|---|---|---|
| "Specify replacement font for SHX file …" on open; big-font prompt | referenced `.shx` or big font is missing from the Fonts/search path | copy the SHX to `Fonts` or a support folder; add `FONTMAP` line `old.shx;new.shx` in `acad.fmp`; set `FONTALT` to your preferred fallback; install the big font (e.g. `gbcbig.shx`) or change STYLE's big font |
| `???` or boxes instead of characters | font lacks the glyphs (CJK in `txt.shx`), or `QTEXTMODE` 1 | Unicode TTF or big-font pair (`gbenor.shx` + `gbcbig.shx`); `QTEXTMODE 0` + `REGEN` |
| Text mirrored or upside-down | `MIRRTEXT` 1 (TEXT mirrored by `MIRROR`); STYLE Effects Backwards/Upside down; rotation ≈ 180°; mirrored UCS; `DIMTXTDIRECTION` | `MIRRTEXT 0`; STYLE → Effects: clear Backwards/Upside down; fix rotation in `TEXTEDIT`; `UCS` `W`; for dims `DIMTXTDIRECTION 0` |
| Typed height ignored | the STYLE has a fixed height ≠ 0, so `TEXT` skips the height prompt | STYLE → Height 0 (ask each time); `TEXTSIZE` default; `SCALETEXT` existing text |
| Text too small/large in viewport or plot | annotative text whose scale list lacks the viewport scale; or model text sized for another plot scale | add the viewport scale (`OBJECTSCALE` or "Add Current Scale"); match `CANNOSCALE` to the viewport; `ANNOALLVISIBLE 1`; or `SCALETEXT` |
| Text invisible but present (`LIST` shows it) | layer off/frozen/VP-frozen; colour = background; annotative scale not in list; `QTEXTMODE`; clipped | layer states; Properties → Annotative; `ANNOALLVISIBLE`; `REGEN`; `DRAWORDER` |
| Style edit doesn't change existing text | text uses another style (Standard vs Annotative) or an override | select → Properties → Style; edit that style; annotative height overrides per scale |
| MText shows `\fArial|b1;` codes | formatting codes displayed literally | double-click to edit in the MText editor; `TEXTEDIT` |
| TTF text plots as thin strokes or a different font | font missing on the plot machine / substituted | install the TTF on that machine; `FONTMAP`; STYLE to a shipped font |

## 5. Dimensions and annotation

| Symptom | Cause | Fix |
|---|---|---|
| Dim text/arrows tiny or huge | `DIMSCALE` left at 1 in a mm drawing plotted at 1:100; or fixed-size dimstyle on an annotative drawing | set `DIMSCALE` to the plot factor (100 for 1:100, 50 for 1:50) **before** creating dims, or use an annotative dimstyle (annotative flag on, `DIMSCALE 0`; `DIMANNO` reports 1) with `CANNOSCALE`; base figures: `ISO-25` in `acadiso.dwt` has `DIMTXT 2.5`, `DIMASZ 2.5`, `DIMSCALE 1`; imperial `Standard` 0.18 in — at 1:1 in mm 2.5 mm text looks tiny on a 1:100 plan until scaled |
| Existing dims ignore the new style | dims keep their creation style; overrides present | select dims → `DIMSTYLE` → Apply (`-DIMSTYLE` `Apply`); clear overrides (`DIMOVERRIDE` → Clear); DIMSTYLE Update |
| Text overlaps arrows / sits outside | `DIMATFIT`, `DIMTMOVE`, `DIMTAD`, `DIMTIX`; text wider than the gap | Dimstyle Fit tab; `DIMTAD`, `DIMTMOVE`, `DIMTIX` |
| Numbers wrong (×25.4, ×0.039, ×100) | `DIMLFAC`, `DIMPOST`, `DIMALT`, units mismatch | `DIMLFAC 1`; `DIMPOST ""`; `DIMALT 0`; check `INSUNITS`/`MEASUREMENT`; verify with `DIST` |
| Dim no longer tracks geometry | associativity lost (object exploded, `DIMASSOC` 0/1 at creation, geometry deleted) | `DIMREASSOCIATE` (`DRE`); create with `DIMASSOC 2`; `DIMDISASSOCIATE` (`DDA`) to freeze values |
| Dim text upside-down/backward | text direction / UCS | `DIMTXTDIRECTION 0`; `DIMTIH`/`DIMTOH` 0; `UCS` `W` |
| Annotative dims/text vanish at some scales | object's scale list lacks the viewport scale | `OBJECTSCALE` add; `CANNOSCALE`; `ANNOALLVISIBLE 1`; `ANNOAUTOSCALE` |
| `DIMDIAMETER`/`DIMRADIUS`/`DIMCENTER` fail in scripts | they need an object pick the core console cannot do | drive with `(command "_.DIMDIAMETER" (list ent pt) ...)` in AutoLISP |
| `Standard`/`Annotative` dimstyle vanished | `-PURGE All * No` removed unused dimstyles | recreate, or start from the template; set a current dimstyle before purging |

## 6. Layers, linetypes, lineweights

| Symptom | Cause | Fix |
|---|---|---|
| "The current layer is frozen" / can't draw | current layer frozen or off | `-LAYER` → `T` (thaw) / `ON` → name; or `-LAYER S 0 ""` then thaw |
| Can't edit/erase objects on a layer | layer **locked** | `-LAYER` → `U` → name; Layer Properties unlock icon |
| Xref layers greyed out, can't rename/freeze | xref-dependent layers are owned by the reference | change in the source drawing, or `XBIND`/`BIND` to import them; Xref palette layer overrides |
| Layer 0 / Defpoints oddities | layer `0` and `Defpoints` cannot be deleted, renamed or purged; geometry on layer `0` inside blocks with ByLayer properties takes colour/linetype/lineweight from the **insert layer**; Defpoints never plots | put block geometry on layer 0 only when it should inherit insert-layer properties (use ByBlock/ByLayer deliberately); put drawing content on real layers; keep Defpoints for non-plotting construction only |
| Layer missing from the plot | Plot column = No Plot; VP Freeze; layer Off; xref layer | Layer Properties → Plot; `VPLAYER`; `-LAYER ON` |
| Linetype shows solid | linetype not loaded in this drawing; layer/object still `Continuous`; `LTSCALE` too small/large; `CELTSCALE` odd; `PSLTSCALE`/`MSLTSCALE` | `-LINETYPE` → `L` → name → `acadiso.lin`; `-LAYER L <ltype>`; `LTSCALE` ≈ plot factor (50–100 for 1:100 mm), `CELTSCALE 1`; Properties → Linetype scale; `REGENALL` |
| Linetype right in model, wrong in viewport | `PSLTSCALE` 0 (paper units for all) vs 1 (scale by viewport) | `PSLTSCALE 1`; confirm viewport scale; `MSLTSCALE 1` |
| Lineweights not displayed | `LWDISPLAY` 0 (status-bar LWT) | click LWT or `LWDISPLAY 1`; set layer lineweight (`-LAYER LW 0.25 WALLS`); turn it off again for speed |
| Lineweights displayed but plot wrong | `CELWEIGHT`/layer weight, plot style, "Plot object lineweights" unchecked | Layer Properties → Lineweight; `LWEIGHT`; page setup → Plot options |

## 7. Units, scale, insertion and viewports

| Symptom | Cause | Fix |
|---|---|---|
| Drawing or inserted block 25.4× too big/small (inches vs mm) | one file is inches (`INSUNITS` 1), the other mm (`INSUNITS` 4); or `INSUNITS` 0 (unitless) so no auto-scaling; `MEASUREMENT` picks default linetype/hatch/template files | check `INSUNITS` and `MEASUREMENT` in both files; `UNITS`/`-UNITS`; one-off: `SCALE` by 25.4 or 1/25.4; set `INSUNITS` in the source before `BLOCK`/`WBLOCK`, then reinsert; `INSUNITSDEFSOURCE`/`INSUNITSDEFTARGET` (default 1 = inches) apply only to unitless drawings; factory metric template: `INSUNITS 4`, `MEASUREMENT 1`; imperial: `INSUNITS 1`, `MEASUREMENT 0` (verified) |
| Inserted block/drawing appears far from the pick point or xref misaligns | wrong base point: source `INSBASE` not 0,0,0; block base point picked by accident | open source, `BASE` → `0,0,0` (or the true datum), save; redefine the block with the right base point; fix the xref path/insertion; `MOVE` with a precise snap |
| Block inserts tinier/huger than expected | unitless block or `INSUNITS` 0 | set source `INSUNITS`; scale at insert (`-INSERT` X/Y/Z); keep units consistent across the block library |
| Viewport scale missing from list (1:100) | drawing's scale list lacks it | `SCALELISTEDIT` → **Reset** (`-SCALELISTEDIT`); re-pick; `CANNOSCALE`; add the same scale to annotative objects |
| Changing viewport scale does nothing | viewport locked, or you're inside with `MSPACE` | unlock (Properties → Display locked No; `MVIEW` → `Lock` → `Off`); select the viewport **border** → Properties → Standard scale/Custom scale; or `ZOOM` `1:100XP` in `MSPACE` |
| Plot scale wrong: tiny, huge, or clipped | "Fit to paper" on; 1:1 used for a 1:100 model; paper ANSI A vs ISO A4; plot area wrong; viewport scale wrong | page setup: ISO A4/A3, Plot area **Layout** (paper space) or Model + Extents/Window, scale 1:1 for layouts (viewport carries the scale) or 1:100 for model mm, **Fit to paper off**, offset 0, CTB chosen; `PREVIEW`; verified chain: `-PLOT Y <layout> "DWG To PDF.pc3" "ISO A4 (210.00 x 297.00 MM)" M L N L 1:1 0,0 Y monochrome.ctb Y N N N <file.pdf> Y Y` |

## 8. Xrefs, images and underlays

| Symptom | Cause | Fix |
|---|---|---|
| Xref "Unresolved" / "Reference not found" after moving files | absolute path stored, folder renamed, drive letter changed, file sent without companions | XREF palette shows saved vs found path → Browse to relink; `-XREF R <name>` reload, `-XREF P <name> <path>`; keep host + xrefs in one folder with relative paths; deliver via `ETRANSMIT` |
| Xref shows old content | source changed, drawing using loaded copy | `-XREF R *`; `XREFNOTIFY 2`; `XLOADCTL` |
| Xref overlaps wrongly | attach vs overlay nesting, insertion/scale/rotation, source units | re-attach or set `XREFTYPE`; `INSUNITS` in source; `-XREF` list |
| Image/PDF underlay not visible | broken path, layer off/frozen, behind opaque hatch, Fade 100%, clipped | External References palette path; layer states; `DRAWORDER`; Properties → Fade; `IMAGECLIP`/`PDFCLIP` |
| Image/underlay frames print or clutter | `IMAGEFRAME` 1 (shown, not plotted) or 2 (plotted); same for `PDFFRAME`, `DWFFRAME`, `XCLIPFRAME`, `WIPEOUTFRAME`; `FRAME` sets all | `IMAGEFRAME 0` hide or 1 show-not-plot; `PDFFRAME 0`; `XCLIPFRAME 0`; `FRAME 0` |
| PDF underlay won't snap | `PDFOSNAP` 0; raster-only PDF; zoomed too far out | `PDFOSNAP 1`; snapping works only on vector PDFs/text; `PDFSHX 1` for text; zoom in; for scans use `PDFIMPORT` (raster) and trace |
| Underlay plots coloured on a monochrome sheet | underlays ignore CTB mapping; brightness/contrast/fade are underlay properties | fade the underlay or pre-process the PDF to grayscale; keep it on a no-plot layer and draw over |

## 9. Plotting and publishing

| Symptom | Cause | Fix |
|---|---|---|
| Plot is blank / only some layers appear | layer Off / No Plot / VP-Frozen; plot area Extents of a stray object; true-colour white on white; empty or off viewport; OLE/underlay hidden; plotted to file | `PREVIEW`; Plot area Layout/Extents/Window; layer Plot column; `VPLAYER`; CTB; `OLEHIDE`; plot to PDF to isolate |
| "Plot style table not found" / plot style missing | CTB/STB not on the Plot Style Table Search Path; drawing uses named styles (`PSTYLEMODE 0`) with a CTB chosen | OPTIONS → Files → Plot Style Table Search Path; `STYLESMANAGER`; pick an installed table (`monochrome.ctb`, `acad.ctb`); plot-style mode is fixed at drawing creation (CTB vs STB templates) |
| Plotter not responding / none configured | missing PC3, offline port, wrong device name | `PLOTTERMANAGER`; use `DWG To PDF.pc3` or "None" (to file); check port; pass the device explicitly to `-PLOT` |
| Colours/lineweights wrong on paper | wrong CTB; "Plot object lineweights" / "Plot with plot styles" unchecked | page setup → Plot options; edit CTB in `STYLESMANAGER` |
| Output clipped | paper size vs scale, offset, centering | correct paper, 1:1 layout, centered, zero offset |
| Background plot never finishes | `BACKGROUNDPLOT` queue/job failed, unwritable path | `VIEWPLOTDETAILS`; `BACKGROUNDPLOT 0` to plot in foreground; check output folder |
| `-PLOT` rejected | prompt order/format changed | use the verified chain in §7; capture prompts once with `F2` |

## 10. Files, recovery, performance

| Symptom | Cause | Fix |
|---|---|---|
| "Drawing is busy" / file locked / read-only | another session/user; stale `.dwl` after a crash; read-only attribute; share permissions | `WHOHAS` shows the owner; close the other session; if crashed, confirm no `acad.exe`, delete `<name>.dwl`/`.dwl2`; check file attributes |
| Crashed — where is my work? | autosave (`SV$`) in `SAVEFILEPATH`; `.bak` beside the DWG | `DRAWINGRECOVERY` (`DRM`) lists candidates; or copy newest `.sv$`/`.bak`, rename to `.dwg`, `RECOVER`; set `SAVETIME` 5–10 and know the folder (OPTIONS → Files → Automatic Save File Location) |
| Autosave file never appears | `SAVETIME` 0, save path unwritable, drawing never saved once | `SAVETIME 10`; local `SAVEFILEPATH`; `SAVEFILE` (read-only) shows the current autosave name |
| Crash on open | corrupt objects, graphics driver, third-party ARX | `RECOVER`; `RECOVERALL`; `AUDIT` → Y twice; `GRAPHICSCONFIG` acceleration off; clean profile; insert into a new drawing; DXF round-trip from a good copy |
| `AUDIT` finds errors | database damage, bad third-party objects, interrupted save | `AUDIT` → `Y`, repeat until `Total errors found 0 fixed 0` (clean file in our probe printed exactly that and `Erased 0 objects`); then `-PURGE`; `RECOVER` if errors persist; `AUDITCTL 1` writes the `.adt` log |
| `PURGE` / `-PURGE` won't remove things | still referenced (block, dimstyle, viewport, current layer/style/linetype); nested dependents (Nested items off); xref-dependent; layer 0/Defpoints; regapps; wrong purge type | `-PURGE All * No` (verified); repeat; tick "Purge Nested Items" (`-PURGE` header showed `Nested items = Off  Orphaned data = Off`); `-PURGE R * N` for regapps; bind/detach xrefs first; `AUDIT`; note All excludes Zero-length geometry, Empty text objects, Orphaned data; template gotcha: Purge All deleted unused `Standard`/`Annotative` dimstyles and `Annotative` text style (verified) |
| REGEN doesn't fix display corruption | real database damage | `AUDIT Y`, `RECOVER`, `REGENALL` |
| AutoCAD slow | acceleration off/bad driver; huge images; big xrefs; `LWDISPLAY` on; thousands of texts; high `VIEWRES`; big hatches; many viewports; proxies; network paths | `GRAPHICSCONFIG`; `IMAGEQUALITY` draft; unload images/xrefs; `LWDISPLAY 0`; `QTEXTMODE 1` while panning (0 before plotting); `VIEWRES` 500–1000; `HPMAXLINES`; `-PURGE R`; `AUDIT`; `XLOADCTL 2`; `PERFANALYZER` (Manage → Performance → Record & Analyze) records a trace to pinpoint the bottleneck |
| Slow startup | network SFSP entries; many LISP loaders; recovery scan of a huge folder; network licence lookup; online features | local support paths; audit `acad.lsp`/`acaddoc.lsp`/`acad.mnl`; test with `/p` profile; clean `%TEMP%`; `ACADLSPASDOC 0` |
| Drawing file suddenly huge | images, OLE, unreferenced blocks, underlays, proxy graphics, many annotation scales, `ISAVEPERCENT` | `-PURGE All * No`, `-PURGE R * N`; detach unused refs; `PROXYGRAPHICS 0`; `AUDIT`; `ISAVEPERCENT 0` for a full save; `WBLOCK` needed items to a fresh file |
| Scale list missing | drawing's list lost or imported | `SCALELISTEDIT` → Reset |
| Team sharing breaks | local xref/font/plot-style/image paths | one shared folder with relative paths; `ETRANSMIT`; shared support path for fonts/CTB; `LAYERSTATE`; `AUDIT` before sending |

## 11. Trust, proxies, licensing

| Symptom | Cause | Fix |
|---|---|---|
| "File is not on a trusted path" / LSP or ARX silently skipped | `SECURELOAD` 1 (prompt) or 2 (block) and the file is outside Trusted Locations; network share untrusted | OPTIONS → Files → **Trusted Locations** → add LISP/CUIx/font folders (use `...` for subfolders), or `TRUSTEDPATHS` (semicolon-separated); `TRUSTEDDOMAINS` for URLs; `APPLOAD` manually; do not make `SECURELOAD 0` a habit — the core console runs at 0, the desktop should stay 1/2. `LEGACYCODESEARCH` should stay 0 |
| Proxy objects: "Proxy objects are not displayed", boxes replace custom objects | drawing made in a vertical/third-party product AutoCAD doesn't understand | install the matching Object Enabler; `PROXYSHOW` 1 all / 2 bounding box / 0 none; `PROXYGRAPHICS 1` stores proxy images; `PROXYNOTICE` controls the warning; ask for an exploded or DXF version; proxies display but cannot be edited, and older-version saves create more of them |
| Licence / sign-in failure ("license checkout timed out", "not signed in") | network licence server unreachable, expired Autodesk ID session, firewall/proxy, clock skew, licensing service stopped | sign in again; check network licence (`ADSKFLEX_LICENSE_FILE`), VPN; restart Autodesk Desktop Licensing Service; verify date/time; contact admin; avoid registry hacks |
| "Drawing was last saved by a non-Autodesk product" | `DWGCHECK` 1/2 detects a foreign writer | open, `AUDIT Y`, `SAVEAS` a fresh DWG; set `DWGCHECK 0` only for trusted sources |

## 12. Quick triage checklist

1. `Esc` `Esc`, `F2` — read the last real prompt; `LIST` the misbehaving object.
2. `(getvar "CLAYER")`, `OSMODE`, `TILEMODE`, `CVPORT`, `INSUNITS`, `MEASUREMENT` — right layer, space, units?
3. `AUDIT` → `Y`; `REGENALL`; `-PURGE All * No`.
4. `ZOOM` `E` — is the model where you think? Check with `DIST`/`ID`.
5. `QSAVE`, close, reopen; or `WBLOCK` the selection to a fresh file; or `DXFOUT`/`OPEN` the DXF.
6. Test in a new drawing from `acadiso.dwt` — if it works there, the cause is a drawing setting/style, not the command.
7. Installation-wide oddities: new profile (`/p`), **Reset Settings to Default**, `GRAPHICSCONFIG` acceleration off, repair/reinstall.
