# Layouts, Viewports and Plotting (AutoCAD 2026)

Model/paper space, layouts and page setups, viewport scaling and layer overrides, annotation scale, plot styles, `PLOT`/`-PLOT` and PDF/DWF publishing, plot stamps and sheet sets — with the verified headless WF2 chain.

## 1. Model space vs paper space

**Model space** holds geometry at real size (mm in `acadiso.dwt`, inches in `acad.dwt`). **Paper space** is a layout: a sheet at physical paper size (A4 = 297 × 210 mm in `acadiso.dwt`) holding a title block plus **floating viewports** that show model space at a chosen scale. A drawing has one Model tab and one or more layouts (`Layout1`, `Layout2` in `acadiso.dwt`); each layout is backed by its own block record (`*Paper_Space`, `*Paper_Space0`, …) and stores its **page setup on the LAYOUT entity** (`AcDbPlotSettings`: DXF 2 device, 4 paper size, 7 plot style table, 40–43 margins, 44/45 paper width/height, 70 plot flags, 142/143 custom scale, 147 standard scale, 148/149 offset).

| System variable | Default (acadiso) | Meaning |
|---|---|---|
| `TILEMODE` | 1 | 1 = Model tab active; **0 = paper space layout active** |
| `CTAB` | "Model" | Current tab name; settable, e.g. `(setvar "CTAB" "SHEET-A4")` (verified) |
| `CVPORT` | 2 | Numeric id of the current viewport (2 = model, 1 = paper space) |
| `MAXACTVP` | 64 | Max simultaneously active viewports (2–64); extras display blank |
| `PSVPSCALE` | 0 | Default view scale for new floating viewports (0 = none) |
| `PSLTSCALE` | 1 | 1 = paper space linetype scaling uses the viewport scale so dashes look right at any scale |
| `MSLTSCALE` | 1 | 1 = model space linetypes scale with the annotation scale |
| `LTSCALE` / `CELTSCALE` | 1 / 1 | Global linetype scale / per-object factor |
| `ANNOALLVISIBLE` | 1 | Show annotative objects for all scales, not only the current one |
| `CANNOSCALE` / `CANNOSCALEVALUE` | "1:1" / 1.0 | Current annotation scale name / read-only numeric value |
| `UCSVP` | 1 | 1 = viewport UCS is fixed and does not follow the active viewport |
| `LAYOUTTAB` / `LAYOUTREGENCTL` | 1 / 2 | Show layout tabs / layout regeneration mode (cached viewports) |

## 2. Layout commands

| Command | What it does | Key options / notes |
|---|---|---|
| `LAYOUT` | Layout management + "Layout from Template" dialog | Hyphen form `-LAYOUT` (cookbook: scriptable, HYPHE) |
| `-LAYOUT` | Command-line layout management | `Copy/Delete/New/Template/Rename/SAveas/Set/?` (verified prompt) |
| `LAYOUTMERGE` | Merge objects of other layouts into one layout | GUI; not in core console |
| `EXPORTLAYOUT` | Flatten the current layout into model space of a **new** drawing | Viewport contents become plain geometry |
| `PSETUPIN` | Import a named page setup from another drawing/template | Core console = 1 |
| `PAGESETUP` / `-PAGESETUP` | Page Setup Manager / command-line page setup for the current layout | See §4 |
| `MODEL` | Switch to the Model tab | Same as `TILEMODE 1` |
| `MSPACE` (MS) / `PSPACE` (PS) | Enter model space inside a viewport / return to paper space | Verified |
| `CHSPACE` | Move objects between model and paper space | Rescales by viewport scale; GUI-only |
| `ALIGNSPACE` / `SPACETRANS` | Align model objects across viewports / convert distances between spaces | — |
| `REGENALL` (REA) | Regenerate drawing and refresh all viewports | After scale/layer edits |
| `MVSETUP` | Classic viewport-setup wizard | GUI-only |

### Verified `-LAYOUT` prompt chains (AutoCAD 2026 core console)

```
Command: -LAYOUT
Enter layout option [Copy/Delete/New/Template/Rename/SAveas/Set/?] <set>: _R
Enter layout to rename <Layout1>: Layout1
Enter new layout name: SHEET-A4
Layout "Layout1" renamed to "SHEET-A4".

...: _New          -> Enter new Layout name <Layout3>: SHEET-A3
...: _Set          -> Enter layout to make current <Layout1>: SHEET-A3
...: _Saveas       -> Enter layout to save to template <SHEET-A3>: SHEET-A3
                      Enter name of output file: C:/.../out/sheet_a4_test.dwt
...: _Template     -> Enter file name: C:/.../out/sheet_a4_test.dwt
                      Enter layout name(s) or [?]: SHEET-A3
...: ?             -> Active Layouts:
                      Layout: Layout1  Block name: *Paper_Space.
                      Layout: Layout2  Block name: *Paper_Space0.
                      Layout: SHEET-A3 Block name: *Paper_Space1.
```

- `_Saveas` writes one layout into a `.dwt`; `_Template` imports layout(s) from a `.dwt` into the current drawing (wildcards/`?` accepted at the layout-name prompt). The Layout from Template **dialog** (`LAYOUT`) does the same interactively.
- `Copy`/`Delete` take the layout name at the same `<set>` prompt; `_Set` switches `TILEMODE` to 0 and makes the layout current.

### Switching spaces

- `TILEMODE 0` enters paper space of the layout named by `CTAB`; `CTAB "Model"` returns to model.
- On a layout, double-click inside a viewport (GUI) or run `MSPACE` to make model space active inside it; `ZOOM`/`PAN` then act on that viewport's view. `PSPACE` returns to the sheet.
- `CVPORT` holds the active viewport id; `VIEWCTR`, `VIEWSIZE`, `TARGET`, `VIEWDIR`, `UCSORG` are per-viewport.
- `VPMAX` maximizes the viewport under the cursor; `VPMIN` restores it (both GUI-only, absent from core console).
- `CHSPACE` rescales objects when moving between spaces — draw title blocks in paper space at 1:1 instead.

## 3. Floating viewports

| Command | What it does | Key options |
|---|---|---|
| `MVIEW` (MV) | Creates floating viewports on a layout and turns existing ones on | `ON/OFF/Fit/Shadeplot/Lock/NEw/NAmed/Object/Polygonal/Restore/LAyer/2/3/4` (verified first prompt) |
| `-VPORTS` / `VPORTS` (VIEWPORT) | Tiled (model) viewport configurations from the command line; also creates layout viewports | `Save/Restore/Delete/Join/SIngle/?/2/3/4/Toggle/MOde` (verified prompt) |
| `VPCLIP` | Clip an existing layout viewport and reshape its border | Select viewport → `Polygonal/Rectangular/Delete` boundary |
| `VPSCALE` / `SCALELISTEDIT` | Report a viewport's scale / edit the scale list used by viewports and annotation | GUI (not in console) |
| `VPLAYER` / `LAYVPI` | Per-viewport layer freeze overrides / freeze in all viewports but the active one | See §5 |

### Creating and scaling a viewport — verified WF2 sequence

```
Command: MVIEW
Specify corner of viewport or [ON/OFF/Fit/Shadeplot/Lock/NEw/NAmed/Object/Polygonal/Restore/LAyer/2/3/4] <Fit>: 15,25
Specify opposite corner: 282,195
Command: MSPACE
Command: ZOOM
... enter a scale factor (nX or nXP) ... <real time>: 1/50XP
Command: PSPACE
```

- `ZOOM 1/50XP` (expression `nXP` or ratio like `1/50XP`) sets the viewport to 1:50 relative to paper space. `nX` scales relative to the current view — **always `nXP` inside a viewport**.
- After this run the VIEWPORT entity reported `DXF 41 = 170` (viewport width, paper units) and `DXF 45 = 8500` (view height, model units). **Scale = group 45 ÷ group 41 = 8500 / 170 = 50** (verified in AutoCAD 2026 core console). DXF 40 is the view height in paper units (= 45/scale), DXF 12 the view centre, DXF 16/17 view direction and target; inspect with `entget`.
- `ZOOM`/`PAN` inside a viewport after setting the scale makes it "Custom". Lock it (`MVIEW` → `Lock` → `ON`, or Properties → Display Locked = Yes); locked viewports still allow model edits.
- `SCALELISTEDIT` edits the named scales (1:1 … 1:100, 1"=1'-0", …). A viewport at a scale not in the list shows "Custom"; custom scales in use by annotative objects/viewports cannot be deleted.
- `MAXACTVP` (64) caps active viewports; beyond that, extra viewports show only borders. `-VPORTS` *named* configurations in model space are tiled viewports, unrelated to layout viewports.

## 4. Page setups

- `PAGESETUP` opens the Page Setup Manager (list of layouts, Set Current, Modify, Import from a saved `.dwt`/`.dwg`, Add). `-PAGESETUP` sets the **current layout's** page setup from the command line using the same prompts as `-PLOT` after the layout name.

Verified `-PAGESETUP` chain (AutoCAD 2026 core console):

```
Command: -PAGESETUP
Enter an output device name or [?] <RustDesk Printer>: DWG To PDF.pc3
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
```

- The page setup is stored on the layout, so every later `PLOT` (dialog, `-PLOT` defaults, `EXPORTPDF`, `PUBLISH`) uses it. `-PLOT` with "Save changes to page setup? Y" writes the answers back to it.
- `PSETUPIN` imports a named page setup from another drawing/template into the current drawing's layouts (also available from Page Setup Manager → Import).
- **Page setup overrides**: when publishing multiple sheets you can force one page setup onto all sheets instead of each layout's own — in the `PUBLISH` dialog via **Page Setup Override** (choose a page setup defined in a template `.dwt`), and in Sheet Set Manager via *Publish → Publish Using Page Setup Override*. The override lives in the publish job / sheet-set data, not in the layouts; layouts keep their own setups.
- `SHOWPAGESETUPFORNEWLAYOUTS` (OFF) controls whether the Page Setup Manager appears for new layouts.

## 5. Per-viewport layer visibility — `VPLAYER`

`VPLAYER` sets **VP Freeze** overrides: a layer can be frozen in one viewport (hidden only there), thawed, or reset to its global state.

- In a layout with viewports `VPLAYER` prompts with the full option set `[?/Freeze/Thaw/Reset/Newfrz/Vpvisdflt]` and lets you pick the viewport(s) (`ALL` or pick). With no viewports on the layout the prompt collapses to `Enter an option [Newfrz/Vpvisdflt]:` (verified in core console).
- `Freeze` / `Thaw` / `Reset` take layer name(s) (wildcards allowed). `Newfrz` creates a new layer frozen in *all* existing viewports. `Vpvisdflt` sets each layer's default visibility for **new** viewports (`V` visible / `F` frozen). `?` lists layers frozen in a viewport.
- In model space `VPLAYER` only offers `Newfrz/Vpvisdflt`; in paper space you can also use the Layer Properties Manager's **VP Freeze** column for the active viewport, or `LAYVPI` to freeze a layer in every viewport except the active one.
- In the Layer Properties Manager, the VP Freeze column shows the active viewport's state; click a viewport on the layer's "VP Freeze" icon to open the Viewports column. VP-frozen layers stay visible/thawed globally — that is the difference from global Freeze.
- Gotcha: an object on a layer frozen in the current viewport disappears but still exists; VP freeze is per viewport and survives in the drawing. Linetypes/lineweights are per-layer too, so override them per viewport with `VPLAYER Vpvisdflt` only — for colour/linetype per viewport use layer overrides or separate layers.

## 6. Annotation scale and `SCALELISTEDIT`

- Annotative objects (text, dimensions, blocks, hatches with Annotative = Yes) carry a list of scales. In model space the current annotation scale is `CANNOSCALE` (e.g. `1:50`); each annotative object displays at the size appropriate to the view scale.
- The status-bar scale list (or `(setvar "CANNOSCALE" "1:50")`) changes the current annotation scale; `ANNOALLVISIBLE 1` shows all scales at once, `0` shows only the current one (lighter viewports).
- In a layout viewport, the viewport scale is matched to the annotation scale when you set `CANNOSCALE` to the same value; annotative text then appears at the right paper height. `MSLTSCALE 1` makes model-space linetypes scale with the annotation scale; `PSLTSCALE 1` does the same inside viewports.
- `SCALELISTEDIT` (Scale List dialog) maintains the named scales offered everywhere; you can add, delete, order, reset standard scales. Custom scales used by annotative objects or viewports cannot be removed until unused.
- `AIOBJECTSCALEADD` (Annotation Scale) adds the current annotation scale to selected annotative objects; the Properties palette shows "Annotative: Yes / Scale: 1:50, 1:100" and lets you add scales.
- Classic alternative: non-annotative text/dims sized for one scale by setting `DIMSCALE` = plot scale factor (e.g. 50 for 1:50) and text heights in paper millimetres × scale. Do not mix both approaches in one style.
- Gotcha: viewport scale changed → annotative text re-sizes automatically, but text/dims with `DIMSCALE` or plain model text do not. Viewport "Custom" scale (not in the scale list) breaks annotative matching; snap the scale to a list entry.

## 7. Plot styles: CTB vs STB

Plot styles decide *how* entities print (colour, lineweight, linetype, screening, fill, end caps/joins) at plot time; drawing colours and lineweights are untouched.

| Concept | Colour-dependent (CTB) | Named (STB) |
|---|---|---|
| Lookup key | Object's plotted colour index (ACI 1–255) | Named style assigned to object/layer |
| `PSTYLEMODE` | 1 (default in `acad.dwt` / `acadiso.dwt`) | 0 |
| `PSTYLEPOLICY` | 1 | 0 |
| Template | `acad.dwt`, `acadiso.dwt` | `acad -Named Plot Styles.dwt`, `acadISO - Named Plot Styles.dwt` |
| Typical use | "Red = 0.25 mm black", screening tables, monochrome by colour | Lineweight/style-driven plotting, true-colour drawings |

`PSTYLEMODE` is read-only: a drawing is CTB or STB for life — pick the template at `NEW` (no CONVERTPSTYLES/CONVERTCTB exists in the AutoCAD 2026 command list). `CPLOTSTYLE`, `DEFLPLSTYLE` (new layers), `DEFPLSTYLE` (new objects) hold the current named plot style; in CTB drawings the plot style is always ByColor. `PLOTSTYLE` sets the current plot style for new objects or assigns a style to selected objects (STB).

Installed plot style tables (13 files, AutoCAD 2026):

| File | Type | Use |
|---|---|---|
| `acad.ctb` | CTB | Default colour-dependent table: pen per ACI colour, lineweight from object/layer |
| `monochrome.ctb` | CTB | Every colour index prints black — the de-facto PDF issue table |
| `Grayscale.ctb` | CTB | Colours converted to greys |
| `Screening 25%.ctb`, `Screening 50%.ctb`, `Screening 75%.ctb`, `Screening 100%.ctb` | CTB | Percentage screening for faded backgrounds |
| `Fill Patterns.ctb` | CTB | Pen set for DWF fill patterns |
| `DWF Virtual Pens.ctb` | CTB | Virtual pen table for DWF publishing |
| `acad.stb` | STB | Default named plot style table |
| `monochrome.stb` | STB | All named styles print black |
| `Autodesk-Color.stb` | STB | Named colour styles |
| `Autodesk-MONO.stb` | STB | Named monochrome styles |

- `STYLESMANAGER` opens the folder holding CTB/STB files; `STYSHWIZ` (Add Plot Style Table wizard) and `R14PENWIZARD` (Add Color-Dependent Plot Style Table) create tables; the Plot Style Table Editor edits lineweight/colour/screening per index or per named style. `PLOTTERMANAGER`/`ADDPLWIZ` do the same for PC3 plotter configurations.
- Resolution at plot time: object colour if explicit, else layer colour (CTB); object plot style, else layer plot style, else ByColor/default (STB). Colour 7 plots black on white paper.
- **Gotcha:** a colour PDF when you expected black usually means the plot style table was not applied: "Plot with plot styles" = No, table left `acad.ctb`/none, or TrueColor objects (CTB only indexes ACI colours). Use an STB drawing for true-colour plots.

## 8. `PLOT` dialog fields

`PLOT` (Design Web Format alias `DWFOUT` in the catalogue; hyphen form `-PLOT`) opens the Plot dialog. With `CMDDIA 0` (core console) the dialog is suppressed; `-PLOT` is the scriptable form.

| Dialog group | Fields | Command-line (`-PLOT`) equivalent |
|---|---|---|
| Page setup | Name (page setup dropdown), Add | layout name prompt; "Save changes to page setup?" |
| Printer/plotter | Name (PC3), Plot to file, Plotter status | output device name prompt |
| Paper size | Paper size list, Number of copies | paper size prompt |
| Plot area | What to plot: Layout / Display / Extents / Limits / Window; Plot from: Model/Layout | `[Display/Extents/Layout/View/Window]` |
| Plot offset | Center the plot, X, Y | `Enter plot offset (x,y)` or `C` for center |
| Plot scale | Fit to paper; scale dropdown; custom mm = units | `1:1` … `1:50`, or `F` |
| Plot style table | Name, Edit…, "Plot with plot styles" | table name (`.` = none) |
| Shaded viewport options | Shade plot: As displayed/Wireframe/Hidden/Conceptual/…; Quality: Draft/Preview/Normal/High | shading options not asked in the simple `-PLOT` chain |
| Plot options | Plot with plot styles, Plot with lineweights, Scale lineweights with plot scale, Plot paperspace last, Hide paperspace objects | Y/N prompts in that order: "Plot paper space first?" then "Hide paperspace objects?" |
| Drawing orientation | Portrait / Landscape, Plot upside down | `[Portrait/Landscape]` + upside-down Y/N |
| Paper units | (follows paper size) | `[Inches/Millimeters]` |

`PREVIEW` shows the sheet as it will plot (`-PLOT` has no preview). `PLOT` with a system printer can also plot to a file (`Write the plot to a file? Y` then a file name); with a `.pc3` file device such as `DWG To PDF.pc3` the command goes straight to the "Enter file name" prompt (verified).

## 9. `-PLOT`: verified full prompt chain (AutoCAD 2026 core console)

From `probe/wf2.lsp` (transcript `out/wf2.out.txt`):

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
Enter file name <C:\...\wf1-SHEET-A4.pdf>: C:/ProgramData/hermes/autocad/out/wf2_plot.pdf
Save changes to page setup [Yes/No]? <N> _Y
Proceed with plot [Yes/No] <Y>: _Y
Effective plotting area:  200.00 wide by 263.00 high
Effective plotting area:  155.96 wide by 205.53 high
Plotting viewport 2.  /  Plotting viewport 3.  /  Plotting viewport 1.
```

Compact token form for scripts/LISP (verified, paper size quoted):

```
-PLOT Y <layout> "DWG To PDF.pc3" "ISO A4 (210.00 x 297.00 MM)" M L N L 1:1 0,0 Y monochrome.ctb Y N N N <file.pdf> Y Y
```

- `Detailed plot configuration? Y` walks every page-setup prompt; `N` accepts stored settings and only asks for what is missing (file name for a file device) — always answer `Y` in scripts.
- `<layout>` must exist (`?` lists layouts; `Model` works when the Model tab has a page setup). Device and paper names must match the PC3 exactly; `?` lists valid names. Landscape A4 also appears as `ISO full bleed A4 (297.00 x 210.00 MM)`.
- "Plot with plot styles? Y" is required for `monochrome.ctb` to act; "Save changes to page setup? Y" persists the whole set on the layout.
- The run produced `out/wf2_plot.pdf` (96,931 bytes) and `out/wf2.dwg`; `out/wf2.log` lists every step OK, including `vp41=170 vp45=8500 scale=50`. The same calls work through `(vl-cmdf ...)` in AutoLISP (`probe/wf2.lsp`: `-LAYOUT _R`, `MVIEW 15,25 282,195`, `MSPACE`, `ZOOM 1/50XP`, `PSPACE`, paper-space `RECTANG`/`LINE`/`-TEXT`, `-PLOT`, `SAVEAS 2018`). In full AutoCAD the chain works as a `.scr` with `FILEDIA 0`, `CMDDIA 0` and `BACKGROUNDPLOT 0`.

## 10. Plotting to PDF

- **PC3 devices.** `DWG To PDF.pc3` is the general-purpose AutoCAD PDF plotter (verified in WF2). Typical 2026 installs also ship `AutoCAD PDF (High Quality Print).pc3`, `AutoCAD PDF (General Documentation).pc3`, `AutoCAD PDF (Smallest File).pc3` and `AutoCAD PDF (Web).pc3` — preset variants differing in compression/DPI; type `?` at the device prompt to list what is installed. Custom paper sizes live in the plotter's Custom Properties.
- **`EXPORTPDF` (EPDF)** exports layouts to PDF using their page setups: choose *Current layout*, *All layouts* or *Selected sheet set*, an output file, and whether multi-sheet output is combined. Available in core console (`console=1`). `EXPORT` also offers PDF among its formats.
- **`PUBLISH`** batches layouts from one or many drawings: sheet list, **Page Setup Override**, *Publish to: Plotter named in page setup / DWF / DWFx / PDF*, single multi-sheet file or separate files, background publishing, save list to a `.dsd`. Hyphen form `-PUBLISH` is listed as the scriptable variant and consumes the `.dsd` saved from the dialog.
- **DWF/DWFx.** `EXPORTDWF` (EDWF) and `EXPORTDWFX` (EDWFX) export the current drawing directly (both in console); the classic route is `-PLOT` to `DWF6 ePlot.pc3` or `DWFx ePlot (XPS Compatible).pc3` (device names as installed). `3DDWF` launches the 3D DWF publisher. `DWFOUT` is a catalogue alias of `PLOT`.
- **Background plot/publish.** `BACKGROUNDPLOT`: 0 = off, 1 = plot only, 2 = publish only (default), 3 = both. With it on, `PLOT` returns before the job finishes; `VIEWPLOTDETAILS` shows the job log, `PLQUIET 1` suppresses dialogs and logs errors for batch runs. Each plot is appended to `plot.log` in the drawing folder, e.g. (verified):
  `C:\ProgramData\hermes\autocad\out\wf2.dwg,SHEET-A4,12/18/2026 7:40:41 AM,<user>,DWG To PDF.pc3,ISO A4 (297.00 x 210.00 MM),1:1,`
  For scripts that check the PDF immediately, set `BACKGROUNDPLOT 0` or poll until the file stops growing.
- **`AUTOPUBLISH`** publishes to DWF/DWFx/PDF automatically to a specified location (Options → Plot and Publish; `AUTODWFPUBLISH`, `PUBLISHALLSHEETS`, `PUBLISHCOLLATE`, `PUBLISHHATCH`).

## 11. Plot stamps

`PLOTSTAMP` (catalogue name "Open OLE", alias `DDPLOTSTAMP`) opens the **Plot Stamp** dialog: text fields for user-defined stamps plus standard fields (drawing name, layout, date/time, login), placement (lower/upper left/right, over the plot area), orientation, font, "Plot stamp on", and "Log file" with a log-file path. Once enabled for a drawing, the stamp is added to every plot of that file and each use is logged. It is a GUI-only command (not in core console, `console=0`); for headless output, stamp the PDF afterwards.

## 12. Sheet Set Manager

- `SHEETSET` (SSM) opens the Sheet Set Manager palette; `NEWSHEETSET` creates a sheet set, `OPENSHEETSET` opens an existing `.dst`. A sheet set is an XML `.dst` file plus a folder structure (Sheets, Views, Resources): it lists drawings, layouts and views, stores custom properties, and links title blocks through **fields**.
- **Fields in title blocks**: insert a title block with attributes, then use `FIELD` (SheetSet category) or map attributes to fields so each sheet shows its own values: sheet number, sheet title, sheet set title/author/project, total sheets, revision, custom properties (field names such as `SheetNumber`, `SheetTitle`, `SheetSetTitle`, `CurrentSheetNumber`, `TotalSheets` in the Field dialog). The same values feed the Sheet List table and the publish.
- **Publishing**: right-click the sheet set (or a subset) → *Publish* → To Plotter / DWF / DWFx / PDF, optionally with a **page setup override** `.dwt`; whole set or selected sheets, one multi-sheet file or separate files. SSM also drives eTransmit ("Archive") and the Sheet List Table.
- Automation: there is no `-SHEETSET` in the AutoCAD 2026 command list and the SSM commands are GUI-only (`console=0`, not scriptable); batch publishing of sheet sets is done through the Publish dialog/`.dsd`, `PUBLISH`, `EXPORTPDF`, or the Sheet Set COM/.NET API (`AcSmSheetSet` objects) from an out-of-process script. Supporting sysvars: `SSMAUTOOPEN 1`, `SSMDETECTMODE ON`, `SSMPOLLTIME 60`, `SSMSHEETSTATUS 2`.

## 13. Templates, layouts and sheet sizes

- Templates (`E:/AutoCAD 2026/UserDataCache/en-us/Template/`): `acadiso.dwt` (metric mm: `INSUNITS 4`, `MEASUREMENT 1`, limits 420×297, `DIMSTYLE ISO-25`, `PSLTSCALE 1`, `MSLTSCALE 1`, `TILEMODE 1`) and `acad.dwt` (imperial); both ship `Layout1`/`Layout2`. Named-plot-style variants: `acad -Named Plot Styles.dwt`, `acadISO - Named Plot Styles.dwt` (+ 3D). Sheet-set starters: `SheetSets/Architectural|Civil|Manufacturing Imperial|Metric.dwt`.
- A4 layout in mm (the WF2 example): sheet 297 × 210, border 5,5 → 292,205, title band 5,160 → 292,160. Keep paper-space geometry at 1:1 in paper units and let the viewport carry the scale.

## 14. Gotchas and troubleshooting

| Symptom | Cause / fix |
|---|---|
| Viewport empty | Layer VP-frozen in that viewport (`VPLAYER`/VP Freeze) or Off; viewport zoomed elsewhere; `MAXACTVP` exceeded. `REGENALL`, re-enter `MSPACE`, `ZOOM E`, reset `ZOOM nXP` |
| Scale shows Custom / wrong | Viewport zoomed with `nX` or panned; set `ZOOM nXP` in `MSPACE`, then lock (`MVIEW Lock ON`). DXF 45/41 confirms the ratio |
| `-PLOT` stalls at a prompt in a script | Missing `FILEDIA 0`/`CMDDIA 0`, or the paper/device name does not match; answer in the exact verified order, `?` lists names |
| Plot is colour although `monochrome.ctb` chosen | "Plot with plot styles" = No, table empty/`acad.ctb`, or TrueColor objects |
| PDF missing right after `-PLOT` in batch | Background publish still running (`BACKGROUNDPLOT 2`); set `BACKGROUNDPLOT 0` or wait for the file to stop growing |
| Viewport borders printed | Viewport layer is plotted; put viewports on a non-plotting layer (Layer Properties: Plot = off) |
| Dashes too long/short in viewport | `PSLTSCALE 1`, tune `LTSCALE`/`CELTSCALE`; in model space `MSLTSCALE 1` |
| Layout lost its page setup after `-LAYOUT _Template` | The template layout carries its own saved setup; re-run `-PAGESETUP` or import a template that has the setup |
| Annotative text tiny/huge | `CANNOSCALE` ≠ viewport scale or the scale is a Custom value; add the scale with `AIOBJECTSCALEADD` or Properties |
| Sheet-set fields show `####` | Field not linked to a sheet set or value longer than the attribute; fix mapping/format |
| Plot stamp missing | `PLOTSTAMP` off, stamp outside the plot area, or the plot ran headlessly (no `PLOTSTAMP` in console) |

## 15. Quick recipes

**New sheet in an existing drawing (metric A4, 1:50, mono PDF):**

```
TILEMODE 0
-LAYOUT _New SHEET-A4
-LAYOUT _Set SHEET-A4
MVIEW 15,25 282,195
MSPACE
ZOOM 1/50XP
PSPACE
-PAGESETUP "DWG To PDF.pc3" "ISO A4 (210.00 x 297.00 MM)" M L N L 1:1 0,0 Y monochrome.ctb Y N N N
-PLOT Y SHEET-A4 "DWG To PDF.pc3" "ISO A4 (210.00 x 297.00 MM)" M L N L 1:1 0,0 Y monochrome.ctb Y N N N "C:/out/SHEET-A4.pdf" Y Y
```

(One command per line as typed at the prompts; in a `.scr` give each prompt answer on its own line — see §9.)

**Copy a layout between drawings:** `-LAYOUT _Saveas <layout> <file.dwt>` in the source, then `-LAYOUT _Template <file.dwt> <layout>` in the target (both verified). **Batch PDF of every layout:** `EXPORTPDF` (all layouts) or `PUBLISH` with PDF selected and a page setup override; set `BACKGROUNDPLOT 0` for synchronous scripting.
