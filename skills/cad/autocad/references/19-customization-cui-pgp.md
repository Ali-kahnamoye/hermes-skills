# Customization: acad.pgp, CUI/CUIX, Linetypes, Hatch Patterns, Fonts, Templates, Options

How to make AutoCAD 2026 yours: aliases and external commands in acad.pgp, the CUI/CUIX interface, custom linetype/hatch/font/template files, the Options dialog, system-variable tools, profiles, custom scales, graphics settings, startup LISP and startup switches.

## 1. Where customization lives

- **`acad.pgp`** — first one on the Support File Search Path (SFSP): user copy in `%APPDATA%\Autodesk\AutoCAD 2026\R25.1\enu\Support\`, shipped original in `...\UserDataCache\en-us\Support\`. Read at startup and each drawing open. `ACADPREFIX` (read-only) = effective support path.
- **`acad.cuix`** — main UI, `%APPDATA%\...\R25.1\enu\` (shipped copy `...\en-us\Support\acad.CUIX`), loaded at startup, reported by `MENUNAME`. Partial CUIx files (`custom.cuix`…) sit in the same folders and load when asked or via the active workspace.
- **`acad.lin`/`acadiso.lin`, `acad.pat`/`acadiso.pat`, SHX/TTF fonts** — shipped in `Support\` and `Fonts\`; your copies go on the SFSP / font path and are used when a linetype, hatch pattern or STYLE references them.
- **`acad.lsp`, `acaddoc.lsp`, `acad.mnl`** — you create them on a support path; loaded at startup, per drawing, or with the menu. **`*.dwt`** templates in `...\en-us\Template\`; CTB/STB plot styles on the plot style search path; profiles export as `.arg`.

## 2. acad.pgp — aliases, synonyms, external commands

### 2.1 Loading

- Each time a drawing is opened, AutoCAD searches the support path and reads **the first `acad.pgp` it finds** (shipped 2026 header).
- Edit only the **User Defined Command Aliases** section at the end (defaults above it don't migrate on upgrade); on duplicates the **User Defined entry wins**.
- Reload in-session: `REINIT` → **PGP File** → OK (dialog only, no `-REINIT`, absent in core console). `ALIASEDIT` (Express Tools "Command Alias Editor") edits the file in a dialog — *Command Aliases*/*Shell Commands* tabs, Add/Remove/Edit, File → Import merges a personal PGP.

### 2.2 Alias syntax

```
; <Alias>,*<Full command name>
L,        *LINE
-H,       *-HATCH
X,        *EXPLODE
```

Alias, comma, `*`, target (command, `-` variant, sysvar name or external command). An alias **cannot shadow a real command** (`LINE` is ignored; `CH` works because the command is `CHANGE`). No spaces; plain ASCII; `;` comments. Guidelines: shorten by ≥2 characters, first char → two → three, suffix relatives (`R`, `RA`, `RE`, `REA`), hyphen = command-line version (`B`/`-B`). Scripts/AutoLISP use full names (`_.LINE`).

### 2.3 External commands

Format: `<Command name>,[<Shell request>],<Bit flag>,[*]<Prompt>,` — flags: `0` wait, `1` start and continue, `3` minimized + don't wait, `5` hidden + don't wait (2 = minimized, 4 = hidden, mutually exclusive); `8` = quote the argument string (names with spaces; breaks space-delimited lists); `*` before the prompt repeats it until Enter.

| Bit | Meaning |
|---|---|
| 1 | don't wait for the application to finish |
| 2 | run minimized |
| 4 | run hidden (2 and 4 are exclusive; 2 wins) |
| 8 | quote the argument string (names with spaces; breaks space-delimited lists) |

```
DEL,       DEL,            8,File to delete: ,
DIR,       DIR,            8,File specification: ,
SH,        ,               1,*OS Command: ,
```

### 2.4 Default aliases — 122 most-used of the 412 (full list `data/aliases.tsv`)

| Alias | Command | Alias | Command | Alias | Command |
|---|---|---|---|---|---|
| `A` | ARC | `AA` | AREA | `AL` | ALIGN |
| `AR` | ARRAY | `ATT` | ATTDEF | `B` | BLOCK |
| `BH` | HATCH | `BO` | BOUNDARY | `BR` | BREAK |
| `C` | CIRCLE | `CH` | PROPERTIES | `CHA` | CHAMFER |
| `CO` | COPY | `D` | DIMSTYLE | `DAL` | DIMALIGNED |
| `DAN` | DIMANGULAR | `DBA` | DIMBASELINE | `DCE` | DIMCENTER |
| `DCO` | DIMCONTINUE | `DDI` | DIMDIAMETER | `DED` | DIMEDIT |
| `DI` | DIST | `DLI` | DIMLINEAR | `DO` | DONUT |
| `DOR` | DIMORDINATE | `DOV` | DIMOVERRIDE | `DR` | DRAWORDER |
| `DRA` | DIMRADIUS | `DRE` | DIMREASSOCIATE | `DT` | TEXT |
| `DX` | DATAEXTRACTION | `E` | ERASE | `ED` | TEXTEDIT |
| `EL` | ELLIPSE | `EX` | EXTEND | `X` | EXPLODE |
| `F` | FILLET | `FI` | FILTER | `G` | GROUP |
| `H` | HATCH | `HE` | HATCHEDIT | `HI` | HIDE |
| `I` | INSERT | `IMP` | IMPORT | `IN` | INTERSECT |
| `J` | JOIN | `L` | LINE | `LA` | LAYER |
| `LE` | QLEADER | `LEN` | LENGTHEN | `LI` | LIST |
| `LT` | LINETYPE | `LTS` | LTSCALE | `LW` | LWEIGHT |
| `M` | MOVE | `MA` | MATCHPROP | `ME` | MEASURE |
| `MI` | MIRROR | `ML` | MLINE | `MLD` | MLEADER |
| `MO` | PROPERTIES | `MS` | MSPACE | `MT` | MTEXT |
| `T` | MTEXT | `MV` | MVIEW | `O` | OFFSET |
| `OP` | OPTIONS | `OS` | OSNAP | `P` | PAN |
| `PE` | PEDIT | `PL` | PLINE | `PO` | POINT |
| `POL` | POLYGON | `PR` | PROPERTIES | `PS` | PSPACE |
| `PU` | PURGE | `QC` | QUICKCALC | `QP` | QUICKPROPERTIES |
| `R` | REDRAW | `RA` | REDRAWALL | `RE` | REGEN |
| `REA` | REGENALL | `REC` | RECTANG | `REG` | REGION |
| `REN` | RENAME | `RO` | ROTATE | `S` | STRETCH |
| `SC` | SCALE | `SCR` | SCRIPT | `SE` | DSETTINGS |
| `SET` | SETVAR | `SL` | SLICE | `SN` | SNAP |
| `SP` | SPELL | `SPL` | SPLINE | `ST` | STYLE |
| `SU` | SUBTRACT | `TB` | TABLE | `TI` | TILEMODE |
| `TO` | TOOLBAR | `TOL` | TOLERANCE | `TR` | TRIM |
| `UC` | UCSMAN | `UN` | UNITS | `UNI` | UNION |
| `V` | VIEW | `VP` | VPOINT | `VS` | VSCURRENT |
| `W` | WBLOCK | `XA` | XATTACH | `XB` | XBIND |
| `XC` | XCLIP | `XL` | XLINE | `XR` | XREF |
| `Z` | ZOOM | `3A` | 3DARRAY | `3DO` | 3DORBIT |
| `3F` | 3DFACE | `3M` | 3DMOVE | `3P` | 3DPOLY |
| `3R` | 3DROTATE | `3S` | 3DSCALE |  |  |

Hyphen family:

| Alias | Command | Alias | Command | Alias | Command | Alias | Command |
|---|---|---|---|---|---|---|---|
| `-B` | -BLOCK | `-H` | -HATCH | `-I` | -INSERT | `-LA` | -LAYER |
| `-LT` | -LINETYPE | `-PU` | -PURGE | `-W` | -WBLOCK | `-XR` | -XREF |
| `-XB` | -XBIND | `-T` | -MTEXT | `-UN` | -UNITS | `-V` | -VIEW |
| `-VP` | -VPOINT | `-AR` | -ARRAY | `-BO` | -BOUNDARY | `-CH` | CHANGE |
| `-G` | -GROUP | `-OS` | -OSNAP | `-P` | -PAN | `-REN` | -RENAME |
| `-ATT` | -ATTDEF | `-ATE` | -ATTEDIT | `-IM` | -IMAGE | `-3DCONFIG` | -GRAPHICSCONFIG |

### 2.5 Synonyms (`acadSynonymsGlobalDB.pgp`)

Second PGP file in `Support\`, 84 everyday words, same `<Synonym>,*<Command>` format; one target per synonym; must not collide with an alias.

| Synonym | Runs | Synonym | Runs |
|---|---|---|---|
| `3DVIEW` | 3DORBIT | `ALIGNTEXT` | TEXTALIGN |
| `ANGLE` | MEASUREMENT | `AZIMUTH` | AUNITS |
| `B-SPLINE` | SPLINE | `BATCHPLOT` | PUBLISH |
| `BEARING` | AUNITS | `BOOLEAN` | UNION |
| `BREAKUP` | EXPLODE | `BUBBLE` | MLEADER |
| `CALCULATOR` | QUICKCALC | `CALLOUT` | MLEADER |
| `CENTRELINE` | CENTERLINE | `CENTREMARK` | CENTERMARK |
| `COIL` | HELIX | `COMBINE` | UNION |
| `COMBINEPOLYLINES` | PEDIT | `CONNECTPOLYLINES` | PEDIT |
| `CONSTRUCTIONLINE` | RAY | `CONTOUR` | SPLINE |
| `CONTOURLINE` | ISOLINES | `COORDINATES` | ID |
| `CROSSSECTION` | SECTION | `CURVE` | SPLINE |
| `CUTANDFILL` | MASSPROP | `DATABASE` | DBCONNECT |
| `DATASOURCE` | DBCONNECT | `DESIGNCENTER` | ADCENTER |
| `DIMENSION` | DIM | `DISASSEMBLE` | EXPLODE |
| `DISPLAYSTYLE` | VISUALSTYLES | `EDITPOLYLINE` | PEDIT |
| `ENVIRONMENT` | WORKSPACE | `EXCHANGE` | APPSTORE |
| `EXPRESSIONS` | QUICKCALC | `FACETS` | ISOLINES |
| `GUIDELINE` | RAY | `ISOMETRICVIEW` | 3DORBIT |
| `KNURL` | HATCH | `LABEL` | MLEADER |
| `LAYERSETTINGS` | LAYERSTATE | `LAYOUTLINE` | XLINE |
| `LENGTH` | DIST | `LOCATION` | ID |
| `LONGSECTION` | SECTION | `MATH` | QUICKCALC |
| `MERGE` | UNION | `MERGEPOLYLINES` | PEDIT |
| `MULTI-SHEETPLOT` | PUBLISH | `MULTILEADER` | MLEADER |
| `MULTILINETEXT` | MTEXT | `NUMBER` | COUNT |
| `OBJECTSNAP` | OSNAP | `PACKAGE` | ETRANSMIT |
| `PARAGRAPH` | MTEXT | `PARALLEL` | OFFSET |
| `POLYLINE` | PLINE | `PRECISION` | OSNAP |
| `PROFILE` | SECTION | `RECOMBINE` | JOIN |
| `REMOVE` | PURGE | `RENDERING` | FACETRES |
| `ROUND` | FILLET | `SELECTIONSTYLE` | PICKADD |
| `SEND` | ETRANSMIT | `SETTINGS` | OPTIONS |
| `SHEET` | LAYOUT | `SMOOTHNESS` | FACETRES |
| `SOLIDFILL` | HATCH | `SPIRAL` | HELIX |
| `SPRING` | HELIX | `STENCIL` | INSERT |
| `STEPPED` | OFFSET | `SYMBOL` | INSERT |
| `TAKEAPART` | EXPLODE | `TEMPORARYLINE` | RAY |
| `TESSELATIONS` | ISOLINES | `THREAD` | HELIX |
| `TRANSMIT` | ETRANSMIT | `UNITE` | JOIN |
| `VOLUME` | MASSPROP | `WALL` | OFFSET |
| `XFER` | XREF | `ZIP` | ETRANSMIT |

## 3. CUI / CUIX — Customize User Interface

`CUI` opens the Customize User Interface dialog, `QUICKCUI` (`QCUI`) the compact variant; `CUIEXPORT`/`CUIIMPORT` move customizations between main CUIx and an enterprise or partial CUIx. A `.cuix` is a ZIP of XML parts plus PNG icons. Parts of shipped `acad.cuix`: `MenuGroup.cui` (group `ACAD` / "AutoCAD", command macros `MenuMacro`), `RibbonRoot.cui` (tabs `RibbonTabSource`, panels, rows, buttons), `ToolbarRoot.cui`, `PopMenuRoot.cui`, `WorkspaceRoot.cui` (`WorkspaceConfig` + per-workspace state), `AcceleratorRoot.cui`, `DoubleClickRoot.cui`, `MouseButtonRoot.cui`, `QuickPropertiesRoot.cui`, `RolloverTooltipRoot.cui`, `QuickAccessToolbarRoot.cui`, `Header.cui` and legacy menu parts (`ImageMenuRoot`, `ScreenMenuRoot`, `TabletMenuRoot`, `DigitizerButtonRoot`, `OverrideRoot`). Roles: **Main CUIx** (editable), **Enterprise CUIx** (read-only), **Partial CUIx** (loaded on top); the menu-group name namespaces elements (`ACAD.ID_TabHome`, `MYGROUP.MYCMD`). Dialog panes: Customizations tree, Command List, Properties, Transfer (migrates old `.mnu`/`.mns`).

### 3.1 Menu macro syntax

| Token | Meaning |
|---|---|
| `^C^C` | cancel twice — start every ribbon/toolbar macro with it |
| `^M` or `;` | Enter |
| `^I` | Tab (cycle options) |
| `_` | language-independent command/option prefix |
| `$M=` | DIESEL expression evaluated before running |

```
^C^C_.LINE
^C^C_.-LAYER;_M;WALLS;;
^C^C_-HATCH;_P;ANSI31;20;0;_S;;
^C^C_.-PURGE;_A;*;_N;
```

AutoLISP only as the last expression: `(vl-cmdf "_.-LAYER" "_M" "WALLS" "")`.

### 3.2 Ribbon, menus, toolbars, loading

| Command / sysvar | Effect |
|---|---|
| `MENU` / `-MENU` | load a menu/CUIx as main customization file |
| `MENULOAD`, `MENUUNLOAD`, `CUILOAD`, `CUIUNLOAD` | load/unload a partial CUIx by menu-group name |
| `-TOOLBAR` (`TO`) | toolbar name or `ALL` → `Show`/`Hide` |
| `RIBBON`, `RIBBONCLOSE`, `RIBBONSTATE` | show/hide ribbon; state read-only (1 = open) |
| `MENUBAR` | 1 = classic pull-down menu bar, 0 (default) hidden |

Ribbon anatomy: tab → panel → rows → Large (3 per row) / Small (3 per row, 3 rows) buttons. Create a command, drag it from the Command List onto a panel; right-click a tab → New Panel; Ribbon → Tabs → New Tab then drag panels in; contextual tabs appear with object selection. At startup the **Main CUIx** + every **Partial CUIx** in the current workspace load automatically (OPTIONS → Files → **Customization Files**). `acad.mnl` loads with `acad.cuix`; a `.mnl` sharing your partial CUIx base name loads with it if on a support path.

### 3.3 Shortcuts, double-click, mouse, tooltips, Quick Properties

- **Shortcut keys** (CUI → Keyboard Shortcuts): keys, Ctrl/Ctrl+Shift/Ctrl+Alt combos, function keys → command or macro. Defaults: Ctrl+1 Properties, Ctrl+2 DesignCenter, Ctrl+0 Clean Screen, Ctrl+9 command line, Ctrl+S QSAVE, Ctrl+P PLOT; Windows shortcuts win conflicts. **Mouse buttons** and temporary override keys are edited in the same dialog (`SHORTCUTMENU` 11 = drawing-area context menus; `TEMPOVERRIDES` 1 = hold-key overrides).
- **Double-click** (52 object types): Text → in-place text editor, MText → MText editor, Block → `BEDIT`, Attribute → `EATTEDIT`, Hatch → `HATCHEDIT`; macros per object type in CUI → Double Click. **Quick Properties** (`QP`, `QPMODE`) shows a per-object-type property subset at the cursor; **rollover tooltips** (`ROLLOVERTIPS` 1, `TOOLTIPS`, `TOOLTIPMERGE`) show properties on hover. Both subsets are edited in the CUI dialog.

### 3.4 Workspaces and gotchas

Shipped (`WorkspaceRoot.cui`): **Drafting & Annotation** (default — `WSCURRENT` in the factory metric template), **3D Basics**, **3D Modeling**. `WSSAVE` saves the current ribbon/toolbar/palette/menu state under a name; `WSCURRENT` names the active workspace and `(setvar "WSCURRENT" "3D Modeling")` switches; `WSAUTOSAVE` 0 = no silent write-back; `WORKSPACELABEL` shows the name on the status-bar gear. Switch from the gear; "Do Not Save Changes to Workspace" discards edits; there is no `WORKSPACE` command. Partial CUIx changes not visible ⇒ active workspace hides that tab/panel or a same-named partial shadows it; Enterprise CUIx is read-only (edit main, `CUIEXPORT`); don't hand-edit CUIX XML; back up `acad.cuix`/`acad.pgp` and export the profile `.arg`.

## 4. Custom linetypes (.lin)

```ini
;; Put custom entries in the User Defined Linetypes section of acadiso.lin
*DASH_DOT_CUSTOM, Custom __ . __ . __ . __ . __
A, 12.7, -6.35, 0, -6.35

*ZIGZAG_CUSTOM, Zigzag /\/\/\/\/\/\/\/\/\/\/\/\/\
A, 5.08, [ZIG,ltypeshp.shx,x=-5.08,s=5.08], -10.16, [ZIG,ltypeshp.shx,r=180,x=5.08,s=5.08], -5.08

*HW_CUSTOM, Hot water supply ---- HW ---- HW ----
A, 12.7, -5.08, ["HW",STANDARD,S=2.54,U=0.0,X=-2.54,Y=-1.27], -5.08
```

Header `*NAME,description`, then one line starting with alignment code `A` (the only legal code). Elements: **positive** = dash, **negative** = gap, **0** = dot, in drawing units (`acadiso.lin` mm, `acad.lin` inch, ~25.4× apart). Complex: `[SHAPE,ltypeshp.shx,x=,y=,s=,r=]` inserts an SHX character; `["TEXT",style,S=,U=,X=,Y=,R=]` inserts STYLE text (`S` size, `U` rotation, `R` relative rotation, `X`/`Y` offset). Load: `-LINETYPE` → `Load` → name → file, or `-LINETYPE L * acadiso.lin`; set per layer `-LAYER L` or current `CELTYPE`. Scale = `LTSCALE` × `CELTSCALE`; `PSLTSCALE` 1 = viewport-scaled in paper space; `MSLTSCALE` 1 = model linetypes follow annotation scale.

Common linetypes (59 in `acadiso.lin`, 45 in `acad.lin`; full table `data/linetypes.tsv`):

| Linetype | Definition |
|---|---|
| `BORDER` | `A, 12.7, -6.35, 12.7, -6.35, 0, -6.35` |
| `CENTER` | `A, 31.75, -6.35, 6.35, -6.35` |
| `DASHED` | `A, 12.7, -6.35` |
| `DASHED2` | `A, 6.35, -3.175` |
| `DASHDOT` | `A, 12.7, -6.35, 0, -6.35` |
| `HIDDEN` | `A, 6.35, -3.175` |
| `HIDDEN2` | `A, 3.175, -1.5875` |
| `PHANTOM` | `A, 31.75, -6.35, 6.35, -6.35, 6.35, -6.35` |
| `DOT` | `A, 0, -6.35` |
| `DIVIDE` | `A, 12.7, -6.35, 0, -6.35, 0, -6.35` |
| `ACAD_ISO02W100` | `A,12,-3` |
| `ACAD_ISO07W100` | `A,0,-3` |
| `FENCELINE1` | `A,6.35,-2.54,[CIRC1,ltypeshp.shx,x=-2.54,s=2.54],-2.54,25.4` |
| `ZIGZAG` | `A,.00254,-5.08,[ZIG,ltypeshp.shx,x=-5.08,s=5.08],-10.16,[ZIG,ltypeshp.shx,r=180,x=5.08,s=5.08],-5.08` |

Gotcha: `HIDDEN` plots solid if the linetype was never loaded, `LTSCALE` is far off, or the layer/object linetype is still `Continuous`; reloading the `.lin` does not redefine an existing linetype — rename it.

## 5. Custom hatch patterns (.pat)

```ini
;; *pattern, description
*MY_CROSS, Diagonal cross 45/-45, 50 mm spacing
45, 0,0, 0, 50
135, 0,0, 0, 50

*ANSI33_CUSTOM, Bronze with alternating dashes (metric acadiso.pat values)
45, 0,0, 0, 6.35
45, 4.49013,0, 0, 6.35, 3.175, -1.5875
```

Header `*NAME,description`; each next line is a line family: **`angle, x-origin, y-origin, delta-x, delta-y [, dash-1, dash-2, …]`**. `angle` = direction in degrees CCW from +X (0 horizontal, 90 vertical, 45 diagonal). `x-origin, y-origin` = point the first line passes through (pattern origin). `delta-x` = offset along the line between successive dashes. `delta-y` = perpendicular spacing between adjacent lines (density). Dashes: positive = drawn dash, negative = gap, `0` = dot; repeating `dash, gap, …`.

Metric `acadiso.pat` is mm (ANSI31 `45, 0,0, 0,3.175`), imperial `acad.pat` inches (`45, 0,0, 0,.125`); `MEASUREMENT` picks the default file. Add custom patterns at the end of `acadiso.pat`/`acad.pat`; a separate `NAME.pat` must be on the support path. Scripting: `-HATCH` → `P` → pattern → scale → angle → `S` → selection → Enter → Enter; verified in the 2026 core console: `-HATCH` `P ANSI31 40 0` `S` `<entity>` `""` `""`. Main sysvars: `HPNAME`, `HPSCALE`, `HPANG`, `HPSPACE`, `HPASSOC`, `HPGAPTOL`, `HPISLANDDETECTION`, `HPMAXLINES`, `HPMAXAREAS`.

Patterns (83 in `acadiso.pat`; full table `data/hatch_patterns.tsv`; the rest are 14 `ACAD_ISOxxW100`, 11 `JIS_*`, `AR-BRELM`, `DOLMIT`, `ESCHER`, `GRATE`, `HOUND`, `PLASTI`):

| Pattern | Meaning | Pattern | Meaning |
|---|---|---|---|
| `SOLID` | Solid fill | `ANSI31` | ANSI Iron, Brick, Stone masonry |
| `ANSI32` | ANSI Steel | `ANSI33` | ANSI Bronze, Brass, Copper |
| `ANSI34` | ANSI Plastic, Rubber | `ANSI35` | ANSI Fire brick, Refractory material |
| `ANSI36` | ANSI Marble, Slate, Glass | `ANSI37` | ANSI Lead, Zinc, Magnesium, Sound/Heat/Elec Insulation |
| `ANSI38` | ANSI Aluminum | `LINE` | Parallel horizontal lines |
| `NET` | Horizontal / vertical grid | `NET3` | Network pattern 0-60-120 |
| `DOTS` | A series of dots | `DASH` | Dashed lines |
| `CROSS` | A series of crosses | `STARS` | Star of David |
| `SQUARE` | Small aligned squares | `TRIANG` | Equilateral triangles |
| `ZIGZAG` | Staircase effect | `HEX` | Hexagons |
| `HONEY` | Honeycomb pattern | `BRICK` | Brick or masonry-type surface |
| `BRSTONE` | Brick and stone | `AR-B816` | 8x16 block elevation stretcher bond |
| `AR-B816C` | 8x16 block elevation stretcher bond with mortar joints | `AR-B88` | 8x8 block elevation stretcher bond |
| `AR-BRSTD` | standard brick elevation stretcher bond | `AR-CONC` | random dot and stone pattern |
| `AR-HBONE` | standard brick herringbone pattern @ 45 degrees | `AR-PARQ1` | 2x12 parquet flooring: pattern of 12x12 |
| `AR-RROOF` | roof shingle texture | `AR-SAND` | random dot pattern |
| `AR-RSHKE` | roof wood shake texture | `CORK` | Cork material |
| `EARTH` | Earth or ground (subterranean) | `GRASS` | Grass area |
| `GRAVEL` | Gravel pattern | `INSUL` | Insulation material |
| `MUDST` | Mud and sand | `SACNCR` | Concrete |
| `STEEL` | Steel material | `SWAMP` | Swampy area |
| `PLAST` | Plastic material |  |  |

Gotchas: `SOLID` is a fill, not a line pattern. "Pattern not found" ⇒ `.pat` off the support path, misspelled name, or `MEASUREMENT` picking the other default file. Scale 1 is dense (metric patterns sit 3.175 mm apart): use 20–50 for 1:20–1:50 details, ~100 for 1:100 plans.

## 6. Fonts — SHX vs TTF, big fonts, FONTALT, FONTMAP

| | SHX | TTF |
|---|---|---|
| Files | `txt`, `simplex`, `romans/romand/romanc/romant`, `italic`, `isocp`, `gothic*`, `times`, `complex`, `scripts`, `ltypeshp` | Windows fonts: `arial.ttf`, `times.ttf`, … |
| STYLE record | group 3 = `.shx`, group 4 = **big font** `.shx` | group 3 = `.ttf`, group 4 empty |
| Missing | "Specify replacement font for SHX file…" prompt, then `FONTALT` | Windows substitution |

79 files ship (`data/fonts.txt`): Latin SHX, symbol SHX (`symap`, `symath`, `greekc`, `special`, `amgdt`), shape files, CJK big fonts (`bigfont.shx`, `chineset.shx`, `gbcbig.shx`, `extfont.shx`, `extfont2.shx`). **Big fonts** cover double-byte character sets: a STYLE has a primary font plus a big font (e.g. `gbenor.shx` + `gbcbig.shx`), set in the STYLE dialog with **Use Big Font**; `-STYLE` does not prompt for it, so use the dialog or edit STYLE group 4.

`FONTALT` (default `simplex.shx` in the metric template) = alternate font for missing SHX. `FONTMAP` points to `acad.fmp`, plain-text lines `oldfont;newfont` checked before FONTALT (`gbcbig;gbcbig.shx`), configured in OPTIONS → Files → Font Mapping File. `STYLE`/`-STYLE` create styles; `TEXTSTYLE` = current style; `TEXTSIZE` default height.

Gotchas: `???` or boxes = SHX lacks the glyphs (use a big font or a TTF); repeated missing-font prompts = install the SHX on a support path or add FONTMAP/FONTALT entries; STYLE height ≠ 0 forces every text on that style to that height (keep 0).

## 7. Templates (DWT)

A `.dwt` is a drawing saved as a template; its layers, styles, dimstyles, linetypes, layouts, page setups, blocks and sysvars seed every new drawing. `QNEW` uses OPTIONS → Files → Template Settings → **Default Template File Name for QNEW**; `NEW` lets you pick; `SAVEAS` → `AutoCAD Drawing Template (*.dwt)` saves one. 18 ship (`data/templates.txt`): `acad.dwt`, `acadiso.dwt`, `acad3D.dwt`, `acadiso3D.dwt`, `-Named Plot Styles` variants, `Tutorial-*`, six `SheetSets/*.dwt`.

Factory contents (probed in the 2026 core console; `out/tmpl_acadiso.dwt.txt`, `out/tmpl_acad.dwt.txt`):

| Property | `acadiso.dwt` | `acad.dwt` |
|---|---|---|
| `INSUNITS` / `MEASUREMENT` | 4 (mm) / 1 | 1 (inch) / 0 |
| `LUNITS`/`LUPREC`/`AUNITS`/`AUPREC` | 2 / 4 / 0 / 0 | 2 / 4 / 0 / 0 |
| Limits | 0,0 – 420,297 | 0,0 – 12,9 |
| `LTSCALE`/`CELTSCALE`/`PSLTSCALE`/`MSLTSCALE` | 1 / 1 / 1 / 1 | 1 / 1 / 1 / 1 |
| `DIMSCALE`/`DIMTXT`/`DIMASZ` | 1 / 2.5 / 2.5 | 1 / 0.18 / 0.18 |
| Current dimstyle | `ISO-25` | `Standard` |
| Layers / linetypes | only `0` / only `Continuous` | only `0` / only `Continuous` |
| Text styles | `Standard` (arial.ttf, h 2.5), `Annotative` (arial.ttf) | `Standard` (arial.ttf, h 0.2), `Annotative` |
| Dimstyles | `Standard`, `Annotative`, `ISO-25` | `Standard`, `Annotative` |
| Layouts / model page setup | `Model`, `Layout1`, `Layout2`; `none_device`, `ISO_A4_(210.00_x_297.00_MM)` | `Model`, `Layout1`, `Layout2`; `none_device`, `ANSI_A_(8.50_x_11.00_Inches)` |

`ISO-25`: `DIMSCALE 1.0`, `DIMTXT 2.5`, `DIMASZ 2.5`, `DIMEXO 0.625`, `DIMEXE 1.25`, `DIMTAD 1`, `DIMDEC 2`; the `Annotative` dimstyle has `DIMSCALE 0.0` with the same 2.5 mm text. Stock templates contain **no** ISO layer table and no title block — only layer `0`. Build your own from `acadiso.dwt`: set units, layers, text/annotative dimstyles, multileader/table styles, loaded linetypes, title-block layout and page setup; save as `.dwt`; point QNEW at it.

## 8. Options, sysvars, profiles, scales, hardware, startup

### 8.1 OPTIONS dialog (`OPTIONS`, `OP`, `PREFERENCES`; no hyphen variant, absent in core console)

| Tab | Key settings |
|---|---|
| **Files** | Support File Search Path + Working path; Trusted Locations; Template Settings (Drawing Template File Location, Default for Sheet Creation, Default for QNEW); printer support file path (plot style search path, PC3/PMP); automatic save file location; Drawing Recovery Log location; Text Editor/Dictionary/Font File Names; Font Mapping File; Temporary Drawing/External Reference File Location; Customization Files (Main/Enterprise/Partial CUIx) |
| **Display** | Window/layout elements, display resolution (arc/segment, circle smoothness), performance (pan/zoom, raster/linetype regen), crosshair size, fade control, colors |
| **Open and Save** | Save format (DWG version), `SAVETIME` 10, thumbnail previews, `ISAVEPERCENT` 50, `ISAVEBAK` 1, demand load, `PROXYGRAPHICS`, `XLOADCTL`, xref log, layout reload |
| **Plot and Publish** | `BACKGROUNDPLOT`, plot stamp, plot style settings, default plot settings, publish collation |
| **System** | Graphics performance / hardware acceleration (opens GRAPHICSCONFIG), graphics display, dbConnect, "Load acad.lsp with every drawing" (`ACADLSPASDOC`), beep |
| **User Preferences** | Double-click editing, insertion units (`INSUNITS`, `INSUNITSDEFSOURCE/TARGET`), lineweight settings (`LWUNITS`, `LWDISPLAY`), coordinate data, object limits, undo, layout tabs. Drafting/3D/Selection tabs hold marker sizes, AutoTrack, osnap options, 3D navigation/tessellation/UCS icon, `PICKADD`, `PICKDRAG`, `PICKFIRST`, `GRIPS`, `PICKBOX`, lasso |
| **Profiles / Online** | Add to List, Set Current, Reset, Rename, Delete, Import/Export `.arg`; Autodesk sign-in, cloud storage |

### 8.2 Profiles, sysvars, scales, graphics

- **Profiles**: the complete user configuration (paths, menus, palettes, options); `CPROFILE` (read-only) = current name. `/p "<profile>"` selects one at startup; the core console accepts `[/p[rofile] <profile>]` and prints "Drawing created using acad.dwt from AutoCAD profile: …" when none is given. Export `.arg` before upgrades.
- **SETVAR (`SET`)**: `SETVAR FILEDIA 0`; `SETVAR ?` lists all; AutoLISP `(getvar "X")` / `(setvar "X" val)`. Read-only ones (`ACADVER`, `DWGNAME`, `DWGPREFIX`, `CPROFILE`, `MENUNAME`…) reject writes. 1038 sysvars exist in the 2026 core engine (`data/sysvars.tsv`).
- **SYSVDLG** (Express Tools *System Variable Editor*): every sysvar by category with value, type, description; double-click to edit; Save/Read `.svf` to transfer settings. GUI only, no `-SYSVDLG` — use `SETVAR`.
- **SYSVARMONITOR**: watches variables against preferred values. Every 2026 core-console probe printed at startup: "**** System Variable Changed **** 2 of the monitored system variables have changed from the preferred value. Use SYSVARMONITOR command to view changes." Add variables, set preferred values, Restore All.
- **SCALELISTEDIT** / `-SCALELISTEDIT`: edit the scale list used by `CANNOSCALE`, annotative objects, viewports and plotting; Add…, Edit…, Delete, Reset, Move Up/Down. Stored per drawing; **Reset** restores defaults (1:1 … 1:100, 2:1, 4:1). Missing `1:100` in viewport dropdowns → Reset. `CANNOSCALE` sets current scale, `CANNOSCALEVALUE` reads it numerically, `ANNOAUTOSCALE` controls auto-adding scales to annotative objects.
- **GRAPHICSCONFIG** / `-GRAPHICSCONFIG` (`3DCONFIG`/`-3DCONFIG` aliases map here): hardware acceleration, card/driver, effects (smooth lines, antialiasing, shadows, materials), adaptive degradation, driver update check. Disabling acceleration is the first test for crashes, ghost lines or slow pans; OPTIONS → System → Graphics Performance opens the same dialog. `WHIPARC` toggles smooth arcs.

### 8.3 Startup LISP files and ACADLSPASDOC

| File | Loaded |
|---|---|
| `acad.lsp` | once per session at startup, **or into every drawing if `ACADLSPASDOC` = 1** |
| `acaddoc.lsp` | with every drawing opened/new — right home for per-drawing setup |
| `acad.mnl`, `<partial>.mnl` | with `acad.cuix` / the same-named partial CUIx |
| `acad2026.lsp`, `acad2026doc.lsp` | Autodesk's own files in the install's `Support\` — never edit |

Put them on a support path. Use `S::STARTUP` for code needing an initialized drawing: `(defun S::STARTUP () (setvar "OSMODE" 4133) (princ))`. `ACADLSPASDOC` (default 0; System tab "Load acad.lsp with every drawing") decides whether `acad.lsp` reloads per drawing. With `SECURELOAD` = 1 or 2, LSP/FAS/VLX/ARX load only from **Trusted Locations** (OPTIONS → Files → Trusted Locations, or `TRUSTEDPATHS`: semicolon-separated, `...` suffix = subfolders); `TRUSTEDDOMAINS` does the same for URLs. Add your support folder; don't switch SECURELOAD off globally.

### 8.4 Startup switches

`acad.exe /t template.dwt` (new drawing from template), `/s <path>` (support path), `/p "<profile>"` (user profile), `/nologo` (no splash), `/product <key>`, `/language <code>`. For a reset use Windows Start → **Reset Settings to Default**. Verified usage of the headless engine (`"E:\AutoCAD 2026\accoreconsole.exe" /?`):

```
AcCoreConsole.exe [/i <input dwg>] /s <script> [/product <product>] [/l <language>]
  [/isolate <userid> <userDataFolder>] [/readonly] [/p[rofile] <profile>]
  [/loadmodule <module>] [/supportfilesmap <suppoutfilemap file path>]
```

Example: `accoreconsole.exe /i drawing.dwg /s test.scr /l en-US`. There is no `/t` — pass a template with `/i acadiso.dwt`; set `FILEDIA 0` and `SECURELOAD 0` in scripts; `/readonly` prevents saving.