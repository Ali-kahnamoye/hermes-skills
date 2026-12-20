# System variables — the ones you actually set, plus the full described list

AutoCAD 2026 exposes **1,038 system variables** (`SETVAR ? *` dump stored in `data/sysvars.tsv` with defaults from
`acadiso.dwt`).  This file: the ~70 you touch in practice (curated), then every sysvar that has a description,
grouped by area.  Search with `python scripts/acad_lookup.py --sysvar <name>`.

Read/write: `(getvar "NAME")`, `(setvar "NAME" value)`, or type the variable name at the command line (SETVAR is
implicit — typing `OSMODE` prompts for a new value).

## The 70 that matter most (scripts ★)

| Var | Typical default (metric) | What it does | Set it when… |
|---|---|---|---|
| `FILEDIA` | 1 | 0 = no file dialogs (use command line / LISP paths) | ★ any script or accoreconsole job |
| `CMDDIA` | 1 | 0 = no dialogs for -PLOT/PAGESETUP etc. | ★ scripts |
| `ATTDIA` | 1 | 0 = attribute values typed at command line, no dialog | ★ inserting blocks with attributes in scripts |
| `ATTREQ` | 1 | 0 = don't prompt for attribute values (defaults used) | batch insertion |
| `ATTMODE` | 1 | attribute display: 0 off, 1 normal, 2 all | visibility of attribs |
| `OSMODE` | 4133 / 0 in template | running object snap bit mask (see below) | ★ 0 in scripts to avoid snapping |
| `DYNMODE` | 3 | dynamic input on/off (0 = off) | ★ scripts & clean command input |
| `CMDECHO` | 1 | echo of commands during scripts (0 to silence) | scripts |
| `SECURELOAD` | 1 | 0 allows loading LISP from untrusted folders | ★ headless scripts (load from C:/work) |
| `TRUSTEDPATHS` | "" | folders where LISP/ARX may load with SECURELOAD=1 | permanent alternative to SECURELOAD 0 |
| `INSUNITS` | 4 (mm) | drawing insertion units: 1 in, 4 mm, 6 m, 0 unitless… | new drawings / blocks / DXF import |
| `MEASUREMENT` | 1 (metric) | 0 imperial, 1 metric — picks acad.pat vs acadiso.pat, default lin/hatch files | templates |
| `LUNITS` | 2 | linear units format: 1 sci, 2 decimal, 3 engineering, 4 architectural, 5 fractional | units setup |
| `LUPREC` | 4 | decimal places shown | units setup |
| `AUNITS` / `AUPREC` | 0 / 0 | angular units (0 decimal deg, 1 DMS, 2 grad, 3 rad, 4 surveyor) / precision | units setup |
| `ANGBASE` / `ANGDIR` | 0 / 0 | 0° direction / clockwise (1) or CCW (0) | surveyor drawings |
| `LUNITS`… | | | |
| `CLAYER` | "0" | current layer | scripts (set before drawing) |
| `CECOLOR` | "BYLAYER" | current object colour | rarely (stay ByLayer) |
| `CELTYPE` | "BYLAYER" | current linetype | rarely |
| `CELWEIGHT` | −1 (ByLayer) | current lineweight | rarely |
| `CELTSCALE` | 1 | linetype scale multiplier for new objects | pattern tuning |
| `LTSCALE` | 1 (metric template) | global linetype scale | when dashes are too long/short |
| `MSLTSCALE` | 1 | model-space linetype scale follows annotation scale | annotative workflow |
| `PSLTSCALE` | 1 | paper-space linetype scaling | layouts |
| `PLINEWID` | 0 | width of new polylines | wide polylines |
| `PLINEGEN` | 0 | linetype generation along polyline (1 = continuous pattern) | polylines with linetypes |
| `FILLETRAD` | 0 | current fillet radius | FILLET before use |
| `CHAMFERA`/`CHAMFERB`/`CHAMFERC`/`CHAMFERD` | 0 | chamfer distances / length / angle | CHAMFER |
| `CHAMMODE` | 0 | 0 = two distances, 1 = length+angle | |
| `MIRRTEXT` | 0 | 1 = mirrored text reads backwards (keep 0) | MIRROR |
| `DIMSCALE` | 1 | overall dimension scale factor (0 = annotative/viewport-based) | ★ non-annotative dims |
| `DIMTXT` | 2.5 | dimension text height | dimstyle |
| `DIMASZ` | 2.5 | arrow size | dimstyle |
| `DIMEXO` / `DIMEXE` | 1.25 / 1.25 (ISO-25: 0.625/1.25?) | extension-line offset / extension | dimstyle |
| `DIMDEC` | 2 | decimal places in dimension values | dimstyle |
| `DIMASSOC` | 2 | 2 = associative dims, 1 = non-assoc, 0 = exploded | ★ keep 2 |
| `DIMSTYLE` | "ISO-25" (iso) / "Standard" (acad) | current dimstyle name | |
| `TEXTSTYLE` | "Standard" | current text style | |
| `TEXTSIZE` | 2.5 | default text height for TEXT | |
| `CANNOSCALE` | "1:1" / varies | current annotation scale | ★ annotative workflow |
| `ANNOAUTOSCALE` | −4 / 4 | auto-add annotation scales; −3/−4 = off variants | batch runs (set −4 or 0) |
| `ANNOALLVISIBLE` | 1 | show annotative objects at all scales | |
| `HATCH`-family | see `10-hatch-boundary.md` | HPSCALE, HPANG, HPASSOC, HPISLANDDETECTION, HPGAPTOL, HPBOUND… | hats |
| `ATT`-variables | see above | ATTDIA, ATTREQ | |
| `FACETRES` | 0.5 | tessellation for shaded/rendered solids (0.01–10) | 3D rendering quality |
| `ISOLINES` | 4 | isolines drawn on 3D solids | 3D display |
| `DISPSILH` | 0 | 1 = silhouettes only (faster/cleaner solids) | 3D display |
| `DELOBJ` | 3 | delete source objects after EXTRUDE/REVOLVE… (bit-coded: 1 profile, 2? — 1 delete, 0 keep) | keep profiles: 0 |
| `PERSPECTIVE` | 0 | 1 = perspective view on | 3D views |
| `VSCURRENT` | "2dWireframe" | current visual style name (`VISUALSTYLES`) | 3D |
| `LIGHTINGUNITS` | 1/2 | 0 generic, 1 American, 2 International photometric | rendering |
| `GRIPS` | 2 | grip display: 0 off, 1 on gripped objects, 2 all | selection |
| `GRIPOBJLIMIT` | 100 | grips shown only when selection ≤ this | big selections |
| `PICKADD` | 2 | 0/1 add to selection set when picking; 2 = window adds | selection behaviour |
| `PICKAUTO` | 1 | window selection by dragging needs this on | |
| `PICKFIRST` | 1 | noun/verb selection (select then command) | |
| `SELECTIONCYCLING` | 0 | 1/2 cycling through overlapping objects | |
| `SELECTIONPREVIEW` | 3 | highlight on hover | |
| `APERTURE` | 10 | osnap pickbox height in pixels | snaps |
| `PICKBOX` | 5 | pickbox size in pixels | |
| `AUTOSNAP` | 63 | AutoSnap marker/tooltip/magnet bits (1 marker, 2 tooltip, 4 magnet, 8 polar, 16 tracking, 32 tooltip) | |
| `POLARMODE` | 0 | polar tracking: 0 relative to last point? bits: 1 = relative to last segment, 2 = additional angles | polar tracking |
| `POLARANG` | 90 | polar angle increment | |
| `ORTHOMODE` | 0 | ortho on | |
| `SNAPMODE` | 0 | snap grid on | |
| `GRIDMODE` | 1 | grid display (1 in acadiso.dwt) | |
| `LIMCHECK` | 0 | limits checking on/off | |
| `SAVETIME` | 10 | autosave interval in minutes | recovery |
| `ISAVEPERCENT` | 50 | incremental save % before full save | perf |
| `BACKGROUNDPLOT` | 2 | background plotting (0 off, 1 plot, 2 publish, 3 both) | scripts: 0 to wait |
| `AUDITCTL` | 0 | 1 = AUDIT writes .ADT report | QA |
| `XREF`-variables | `VISRETAIN`, `XREFLAYER`, `XREFOVERRIDE`, `XREFNOTIFY`, `XREFTYPE` | xref layer/notification behaviour | xref workflows |
| `PROXYSHOW` | 1 | proxy display (0 none, 1 image, 2 all) | proxy drawings |
| `PROXYGRAPHICS` | 1 | store proxy graphics with the drawing | saving for others |
| `NAVVCUBEDISPLAY` | 3 | viewcube on/off | clean exports |
| `TILEMODE` | 1 | 1 = model tab (ModelSpace active), 0 = active layout | ★ scripts switching spaces |
| `CTAB` | "Model" | current tab/layout name | |
| `DWGNAME` | "acadiso.dwt" | current file name (read-only) | |
| `DWGPREFIX` | path | folder of current drawing (read-only) | |
| `DBMOD` | 0 | modified flag (bit 1 = drawing modified) | save logic |
| `ERRNO` | | last AutoLISP error code | |
| `COPYMODE` | 0/1 | 0 = multiple copies (old style), 1 = single copy | COPY |
| `OFFSETDIST` | 0 | last OFFSET distance | |
| `MIRRTEXT` | 0 | see above | |
| `EDGEMODE` | 1 | TRIM/EXTEND edge behaviour: 0 = use edge as-is, 1 = extend edge to implied intersection | |
| `PROJMODE` | 1 | TRIM/EXTEND projection | |

★ = must be set at the top of any unattended/batch script (CONCEPT: 74mph calls FILEDIA/CMDDIA/ATTDIA/ATTREQ/OSMODE/DYNMODE "the KEY variables").

**OSMODE bit codes** (sum them): 1 ENDP, 2 MID, 4 CEN, 8 NOD, 16 QUA, 32 INT, 64 INS, 128 PER, 256 TAN, 512 NEA, 1024 QUI, 2048 APPINT, 4096 EXT, 8192 PAR, 16384? (nothing) — default 4133 = 1+2+4+32+4096 (END, MID, CEN, INT, EXT). To set: `(setvar "OSMODE" 4133)` or type `OSNAP` → dialog.



## All sysvars with descriptions (grouped)


### Dimensioning (DIM*) (68)

| Variable | Default | RO | Description | Notes |
|---|---|---|---|---|
| `DIMADEC` | 0 |  | Number of precision places for angular dimension values |  |
| `DIMALT` | OFF |  | Controls display of alternate units in dimensions: 0=off 1=on |  |
| `DIMALTD` | 2 |  | Number of decimal places in alternate dimension units |  |
| `DIMALTF` | 25.4000 |  | Multiplier for alternate dimension units |  |
| `DIMALTRND` | 0.0000 |  | Rounding value for alternate dimension units |  |
| `DIMALTTD` | 2 |  | Decimal places for tolerance values in alternate units |  |
| `DIMALTU` | 2 |  | Units format for alternate dimension units (1-8) |  |
| `DIMALTZ` | 0 |  | Zero suppression for alternate unit dimension values |  |
| `DIMAPOST` | — |  | Text prefix or suffix for alternate dimension measurement |  |
| `DIMASO` | ON |  | Controls associativity of dimension objects (legacy): replaced by DIMASSOC | Replaced by DIMASSOC in AutoCAD 2002. Still accepted as an alias but obsolete. |
| `DIMASSOC` | 2 |  | Controls dimension associativity: 0=exploded 1=non-associative 2=associative | Replaced the legacy DIMASO variable. |
| `DIMASZ` | 0.1800 |  | Controls arrowhead size in dimensions |  |
| `DIMATFIT` | 3 |  | Determines text/arrow arrangement when space is insufficient (0-3) | Replaced the obsolete DIMFIT variable. |
| `DIMAUNIT` | 0 |  | Units format for angular dimensions: 0=decimal degrees 1=DMS 2=grads 3=radians |  |
| `DIMAZIN` | 0 |  | Zero suppression for angular dimensions |  |
| `DIMBLK` | — |  | Sets arrowhead block at dimension line ends |  |
| `DIMBLK1` | — |  | First arrowhead block when DIMSAH is on |  |
| `DIMBLK2` | — |  | Second arrowhead block when DIMSAH is on |  |
| `DIMCEN` | 0.0900 |  | Controls center mark or centerline drawing: negative=centerlines positive=marks 0=none |  |
| `DIMCLRD` | 0 |  | Color for dimension lines and arrowheads |  |
| `DIMCLRE` | 0 |  | Color for extension lines |  |
| `DIMCLRT` | 0 |  | Color for dimension text |  |
| `DIMDEC` | 4 |  | Number of decimal places for primary dimension units |  |
| `DIMDLE` | 0.0000 |  | Dimension line extension beyond oblique strokes |  |
| `DIMDLI` | 0.3800 |  | Spacing of dimension lines in baseline dimensions |  |
| `DIMDSEP` | . |  | Single-character decimal separator for decimal dimensions |  |
| `DIMEXE` | 0.1800 |  | Extension line extension beyond the dimension line |  |
| `DIMEXO` | 0.0625 |  | Extension line offset from the origin points |  |
| `DIMFIT` | 3 |  | Obsolete: replaced by DIMATFIT and DIMTMOVE | Use DIMATFIT and DIMTMOVE instead. |
| `DIMFRAC` | 0 |  | Sets fraction format when DIMLUNIT is 4 or 5: 0=horizontal 1=diagonal 2=not stacked |  |
| `DIMGAP` | 0.0900 |  | Distance from dimension text to the gap in the dimension line |  |
| `DIMJUST` | 0 |  | Horizontal positioning of dimension text (0-4) |  |
| `DIMLDRBLK` | — |  | Arrow type for leaders |  |
| `DIMLFAC` | 1.0000 |  | Scale factor for linear dimension measurements |  |
| `DIMLIM` | OFF |  | Generates dimension limits as default text: 0=off 1=on |  |
| `DIMLUNIT` | 2 |  | Sets units for all dimension types except angular (1-6) | 1=scientific 2=decimal 3=engineering 4=arch stacked 5=fractional 6=Windows desktop. Replaced obsolete DIMUNIT. |
| `DIMLWD` | -2 |  | Lineweight for dimension lines |  |
| `DIMLWE` | -2 |  | Lineweight for extension lines |  |
| `DIMPOST` | — |  | Text prefix or suffix for primary dimension measurement |  |
| `DIMRND` | 0.0000 |  | Rounds all dimensioning distances to the specified value |  |
| `DIMSAH` | OFF |  | Controls display of different arrowhead blocks at each dimension end: 0=off 1=on |  |
| `DIMSCALE` | 1.0000 |  | Overall scale factor applied to all dimensioning variables | Set to match the drawing plot scale. 0=scales by the viewport scale factor. |
| `DIMSD1` | OFF |  | Suppresses first dimension line: 0=show 1=suppress |  |
| `DIMSD2` | OFF |  | Suppresses second dimension line: 0=show 1=suppress |  |
| `DIMSE1` | OFF |  | Suppresses display of first extension line: 0=show 1=suppress |  |
| `DIMSE2` | OFF |  | Suppresses display of second extension line: 0=show 1=suppress |  |
| `DIMSOXD` | OFF |  | Suppresses dimension lines outside extension lines: 0=off 1=on |  |
| `DIMSTYLE` | Standard | RO | Shows or sets the current dimension style name | Can be set via SETVAR or -DIMSTYLE to activate a named dimension style. |
| `DIMTAD` | 0 |  | Vertical position of text relative to the dimension line (0-4) |  |
| `DIMTDEC` | 4 |  | Number of decimal places in tolerance values |  |
| `DIMTFAC` | 1.0000 |  | Scale factor for dimension fraction and tolerance text height |  |
| `DIMTIH` | ON |  | Controls text position inside extension lines: 0=aligned with dimension 1=horizontal |  |
| `DIMTIX` | OFF |  | Forces text between extension lines: 0=off 1=on |  |
| `DIMTM` | 0.0000 |  | Minimum (lower) tolerance limit for dimension text |  |
| `DIMTMOVE` | 0 |  | Sets dimension text movement rules: 0=moves line 1=adds leader 2=moves freely | Replaced part of the obsolete DIMFIT variable. |
| `DIMTOFL` | OFF |  | Draws dimension line between extensions even when text is outside: 0=off 1=on |  |
| `DIMTOH` | ON |  | Controls text position outside extension lines: 0=aligned 1=horizontal |  |
| `DIMTOL` | OFF |  | Appends tolerances to dimension text: 0=off 1=on |  |
| `DIMTOLJ` | 1 |  | Vertical justification for tolerance values (0-2) |  |
| `DIMTP` | 0.0000 |  | Maximum (upper) tolerance limit for dimension text |  |
| `DIMTSZ` | 0.0000 |  | Size of oblique strokes used instead of arrowheads |  |
| `DIMTVP` | 0.0000 |  | Vertical position of dimension text above or below the dimension line |  |
| `DIMTXSTY` | Standard |  | Text style used for dimension annotations |  |
| `DIMTXT` | 0.1800 |  | Height of dimension text |  |
| `DIMTZIN` | 0 |  | Zero suppression in tolerance values |  |
| `DIMUNIT` | 2 |  | Obsolete: replaced by DIMLUNIT and DIMFRAC | Use DIMLUNIT and DIMFRAC instead. |
| `DIMUPT` | OFF |  | Controls user-positioned text: 0=cursor moves dimension line 1=cursor moves text |  |
| `DIMZIN` | 0 |  | Zero suppression in primary unit dimension values |  |

### Hatch (HP*) (8)

| Variable | Default | RO | Description | Notes |
|---|---|---|---|---|
| `HPANG` | 0 |  | Specifies the default hatch pattern angle |  |
| `HPASSOC` | 1 |  | Controls whether hatch patterns are associative: 0=non-associative 1=associative |  |
| `HPBOUND` | 1 |  | Controls object type created by BHATCH/BOUNDARY: 0=region 1=polyline |  |
| `HPDOUBLE` | 0 |  | Specifies hatch doubling for user-defined patterns: 0=off 1=on |  |
| `HPGAPTOL` | 0.0000 |  | Sets a gap tolerance for hatch boundary detection |  |
| `HPNAME` | ANSI31 |  | Sets a default hatch pattern name |  |
| `HPSCALE` | 1.0000 |  | Specifies the default hatch pattern scale factor |  |
| `HPSPACE` | 1.0000 |  | Specifies hatch line spacing for user-defined patterns |  |

### Drafting aids, picks, grips, dynamic input (34)

| Variable | Default | RO | Description | Notes |
|---|---|---|---|---|
| `APBOX` | 0 |  | Turns the AutoSnap aperture box on (1) or off (0) |  |
| `APERTURE` | 10 |  | Sets the object snap target height in pixels (1-50) |  |
| `AUTOSNAP` | 63 |  | Controls AutoSnap marker, tooltip, and magnet behavior (bit-code sum) | 1=marker 2=tooltip 4=magnet 8=polar 16=tracking 32=tooltips |
| `DYNMODE` | 0 |  | Controls Dynamic Input display: 0=off 1=pointer only 2=dimensional only 3=both | Set to 0 in scripts to suppress dynamic input and improve performance. |
| `DYNPICOORDS` | 0 |  | Controls pointer input coordinate format: 0=relative 1=absolute |  |
| `DYNPIFORMAT` | 0 |  | Controls pointer input format: 0=polar 1=Cartesian |  |
| `DYNPIVIS` | 1 |  | Controls when pointer input tooltips display: 0=never 1=at prompts 2=always |  |
| `DYNPROMPT` | 1 |  | Controls display of prompts in Dynamic Input tooltips: 0=off 1=on |  |
| `GRIDMODE` | 1 |  | Turns grid display on (1) or off (0) |  |
| `GRIDUNIT` | 0.5000,0.5000 |  | Specifies the grid spacing (X and Y) for the current viewport |  |
| `GRIPCOLOR` | 150 |  | Controls the color of unselected grips (outline boxes) |  |
| `GRIPHOT` | 12 |  | Controls the color of selected (hot) grips |  |
| `GRIPS` | 2 |  | Controls use of selection set grips: 0=off 1=on |  |
| `GRIPSIZE` | 5 |  | Sets the size of the grip box in pixels (1-255) |  |
| `ORTHOMODE` | 0 |  | Turns Ortho mode on (1) or off (0) | Occasionally set in scripts to constrain movement to horizontal or vertical. |
| `OSMODE` | 4133 |  | Sets running object snap modes using a bit-code sum | Key bits: 1=ENDpoint 2=MIDpoint 4=CENter 8=NODe 32=INTersection 512=NEArest. Set to 0 in scripts requiring exact coordinate input with no… |
| `OSNAPCOORD` | 2 |  | Controls whether command-line coordinates override running object snaps (0-2) | 0=snaps override 1=script input overrides 2=keyboard always overrides. |
| `PICKADD` | 2 |  | Controls whether subsequent selections add to or replace the selection set (0-2) | Value 2 (add with Shift=remove) added in AutoCAD 2012. |
| `PICKAUTO` | 5 |  | Controls automatic windowing at Select Objects prompt: 0=off 1=on |  |
| `PICKBOX` | 3 |  | Sets the object selection target height in pixels |  |
| `PICKDRAG` | 2 |  | Controls selection window method: 0=click two corners 1=click and drag |  |
| `PICKFIRST` | 1 |  | Controls selection sequence: 0=verb-noun 1=noun-verb (select then issue command) |  |
| `PICKSTYLE` | 1 |  | Controls group and associative hatch selection: 0=none 1=group 2=assoc hatch 3=both |  |
| `POLARDIST` | 0.0000 |  | Sets the snap increment when SNAPSTYL is set to 1 (polar snap) |  |
| `POLARMODE` | 0 |  | Controls settings for polar and object snap tracking (bit-code) |  |
| `SELECTIONCYCLING` | 0 |  | Controls selection cycling when objects overlap: 0=off 1=cycle 2=cycle with dialog | Set to 0 in scripts requiring predictable first-pick selection behavior. |
| `SELECTIONPREVIEW` | 3 |  | Controls selection preview highlighting effect: 0=off 1=at command preview 2=hover 3=both |  |
| `SNAPANG` | 0 |  | Sets snap and grid rotation angle for the current viewport |  |
| `SNAPBASE` | 0.0000,0.0000 |  | Sets the snap and grid origin point relative to current UCS |  |
| `SNAPISOPAIR` | 0 |  | Controls the current isometric plane: 0=left 1=top 2=right |  |
| `SNAPMODE` | 0 |  | Turns Snap mode on (1) or off (0) |  |
| `SNAPSTYL` | 0 |  | Sets snap style for the current viewport: 0=standard 1=isometric |  |
| `SNAPTYPE` | 0 |  | Sets the snap type for the current viewport: 0=standard 1=polar |  |
| `SNAPUNIT` | 0.5000,0.5000 |  | Sets the snap spacing (X and Y) for the current viewport |  |

### Layers, linetypes, lineweights, properties (16)

| Variable | Default | RO | Description | Notes |
|---|---|---|---|---|
| `CELTSCALE` | 1.0000 |  | Sets the current object linetype scale factor (multiplied by the global LTSCALE) |  |
| `CELTYPE` | BYLAYER |  | Sets the linetype of new objects |  |
| `CELWEIGHT` | -1 |  | Sets the lineweight of new objects (-1=BYLAYER -2=BYBLOCK or a specific value in hundredths of mm) |  |
| `CLAYER` | 0 |  | Sets the current layer | One of the most commonly set variables in scripts. Equivalent to -LAYER S layername. |
| `CPLOTSTYLE` | ByColor | RO | Controls the current plot style for new objects |  |
| `DEFLPLSTYLE` | ByColor | RO | Specifies the default plot style for new layers |  |
| `DEFPLSTYLE` | ByColor | RO | Specifies the default plot style for new objects |  |
| `LINEFADING` | OFF |  | Controls fading display of lines at their ends: 0=off 1=on |  |
| `LTSCALE` | 1.0000 |  | Sets the global linetype scale factor for the drawing | One of the most commonly set variables in batch scripts. Controls linetype appearance globally across all objects. |
| `LWDEFAULT` | 25 |  | Sets the default lineweight value |  |
| `LWDISPLAY` | OFF |  | Controls whether lineweight is displayed: 0=off 1=on |  |
| `LWUNITS` | 1 |  | Controls lineweight unit display: 0=inches 1=millimeters |  |
| `MSLTSCALE` | 1 |  | Controls whether model space linetypes scale by the annotation scale: 0=no 1=yes |  |
| `PLINEGEN` | 0 |  | Sets how linetype patterns generate around polyline vertices: 0=from each vertex 1=across full length | Set to 1 for continuous linetype patterns on polylines: recommended for most drawings. |
| `PLINEWID` | 0.0000 |  | Stores the default polyline width |  |
| `PSLTSCALE` | 1 |  | Controls paper space linetype scaling: 0=no special scaling 1=viewport scale applied | Set to 1 so linetypes appear correctly scaled when viewed through a viewport in paper space. |

### Text & styles (5)

| Variable | Default | RO | Description | Notes |
|---|---|---|---|---|
| `TEXTEVAL` | 0 |  | Controls evaluation of text strings in AutoLISP (command) function: 0=literal 1=evaluate |  |
| `TEXTFILL` | 1 |  | Controls filling of TrueType fonts while plotting: 0=outline only 1=filled |  |
| `TEXTQLTY` | 50 |  | Sets TrueType font resolution tessellation fineness (0-100) |  |
| `TEXTSIZE` | 0.2000 |  | Sets the default height for new single-line text objects | Useful in scripts that create standard text annotations. |
| `TEXTSTYLE` | Standard |  | Sets the name of the current text style | Can be set via SETVAR to switch the active text style during a batch run. |

### Annotation scaling (4)

| Variable | Default | RO | Description | Notes |
|---|---|---|---|---|
| `ANNOAUTOSCALE` | -4 |  | Controls automatic addition of scales to annotative objects when CANNOSCALE changes | Set to -4 to prevent automatic scale additions during batch runs. |
| `ANNOTATIVEDWG` | 0 |  | Specifies whether the drawing behaves as an annotative block |  |
| `CANNOSCALE` | 1:1 |  | Sets the current annotation scale name for model space or paper space | Setting this in a script changes the active annotation scale. Example value: "1:100". |
| `CANNOSCALEVALUE` | 1.000000000 | RO | Returns the current annotation scale as a numeric ratio | Read-only computed value of CANNOSCALE. |

### Blocks, attributes, xrefs (14)

| Variable | Default | RO | Description | Notes |
|---|---|---|---|---|
| `ATTDIA` | 1 |  | Controls whether INSERT uses a dialog for attribute entry: 0=command line 1=dialog | CRITICAL: Set to 0 at the start of any script that inserts attributed blocks. Without this, the attribute dialog pauses the script waitin… |
| `ATTMODE` | 1 |  | Controls display of attributes: 0=off 1=normal 2=all visible |  |
| `ATTREQ` | 1 |  | Controls whether INSERT prompts for attribute values: 0=use defaults (no prompt) 1=prompt | Set to 0 to skip all attribute prompts during batch insertion. More aggressive than ATTDIA alone. |
| `BINDTYPE` | 0 |  | Controls how xref names are handled when binding: 0=bind style (Xref/Block) 1=insert style | Important when batch-binding xrefs. Determines whether the separator is a pipe / or underscore _. |
| `DEMANDLOAD` | 3 |  | Controls xref demand loading: 0=off 1=on if source modified 2=always |  |
| `INSBASE` | 0.0000,0.0000,0.0000 |  | Stores the insertion base point set by the BASE command |  |
| `INSUNITS` | 1 |  | Specifies drawing units for drag-and-drop from DesignCenter (0-21) | 0=unitless 1=inches 2=feet 4=mm 5=cm 6=meters. Set to match the drawing's native units for consistent block insertion. |
| `REFEDITNAME` | — | RO | Stores the reference file name during in-place reference editing | Empty when not editing a reference. Read-only. |
| `XCLIPFRAME` | 2 |  | Controls visibility of xref clipping boundaries: 0=hidden 1=visible not plotted 2=visible and plotted | Value 2 (visible and plotted) added in AutoCAD 2012. |
| `XLOADCTL` | 2 |  | Turns xref demand loading on and off: 0=disabled 1=opens xref directly 2=opens copy |  |
| `XLOADPATH` | C:\Users\NIGHTM~1\AppD |  | Specifies the path for temporary copies of demand-loaded xref files |  |
| `XREFCTL` | 0 |  | Controls whether external reference log (.XLG) files are written: 0=no 1=yes |  |
| `XREFNOTIFY` | 2 |  | Controls notification for updated or missing xrefs: 0=none 1=tray icon 2=tray icon + alert dialog |  |
| `XREFTYPE` | 0 |  | Controls default reference type when attaching xrefs: 0=attach 1=overlay |  |

### Plotting / output (4)

| Variable | Default | RO | Description | Notes |
|---|---|---|---|---|
| `BACKGROUNDPLOT` | 2 |  | Controls background plotting: 0=disabled 1=plot only 2=publish only 3=both | Allows the AutoCAD session to stay responsive while plotting in the background. |
| `PDFSHX` | 1 |  | Controls whether SHX text in PDF underlays is searchable and selectable: 0=off 1=on |  |
| `PLOTROTMODE` | 2 |  | Controls the orientation of plots (0-2) |  |
| `UCSORTHO` | 1 |  | Determines whether the related orthographic UCS restores automatically: 0=off 1=on |  |

### 3D modelling, view, render, navigation (13)

| Variable | Default | RO | Description | Notes |
|---|---|---|---|---|
| `CAMERADISPLAY` | 0 |  | Controls whether camera objects are displayed: 0=hidden 1=shown |  |
| `CAMERAHEIGHT` | 0.0000 |  | Specifies the default height for new camera objects |  |
| `DELOBJ` | 3 |  | Controls whether source objects are deleted after 3D solid creation | AutoCAD 2012+ accepts negative values (-1 to -3) to delete without prompting. Useful in batch solid-creation scripts. |
| `DISPSILH` | 0 |  | Controls display of silhouette curves on solid objects in wireframe: 0=off 1=on |  |
| `FACETRES` | 0.5000 |  | Adjusts smoothness of shaded objects and hidden-line removal (0.01-10.0) |  |
| `ISOLINES` | 4 |  | Specifies number of isolines per surface on solid objects (0-2047) |  |
| `SOLIDCHECK` | 1 |  | Turns solid validation on (1) or off (0) |  |
| `SOLIDHIST` | 0 |  | Controls whether new composite solids keep a history of their original parts: 0=no history 1=keep history | Set to 0 in batch scripts that create solids to keep drawing size down. |
| `TARGET` | 0.0000,0.0000,0.0000 | RO | Stores the location of the target point for the current viewport | Read-only. |
| `TILEMODE` | 1 |  | Controls Model/Layout tab: 0=paper space layout active 1=model space active | Set to 1 to ensure scripts run in model space. Set to 0 to switch to paper space for plotting. |
| `VIEWDIR` | 0.0000,0.0000,1.0000 | RO | Stores the viewing direction in the current viewport | Read-only. |
| `VSMAX` | 133.4353,74.7268,0.000 | RO | Stores the upper-right corner of the current viewport's virtual screen | Read-only. |
| `VSMIN` | -90.7950,-52.2814,0.00 | RO | Stores the lower-left corner of the current viewport's virtual screen | Read-only. |

### Coordinates, UCS, display (23)

| Variable | Default | RO | Description | Notes |
|---|---|---|---|---|
| `ELEVATION` | 0.0000 |  | Stores the current elevation relative to current UCS for the current viewport |  |
| `EXTMAX` | -1.0000E+20,-1.0000E+2 | RO | Stores the upper-right point of the drawing extents | Updated after ZOOM Extents or REGEN. Read-only. |
| `EXTMIN` | 1.0000E+20,1.0000E+20, | RO | Stores the lower-left point of the drawing extents | Updated after ZOOM Extents or REGEN. Read-only. |
| `EXTNAMES` | 1 |  | Sets maximum length for named object names: 0=31 chars (R13 limit) 1=255 chars (modern) | Should always be 1 in modern drawings. |
| `LIMCHECK` | 0 |  | Controls whether objects can be created outside drawing limits: 0=allow 1=reject |  |
| `LIMMAX` | 12.0000,9.0000 |  | Stores the upper-right drawing limits for the current space |  |
| `LIMMIN` | 0.0000,0.0000 |  | Stores the lower-left drawing limits for the current space |  |
| `PLINETYPE` | 2 |  | Controls whether AutoCAD uses optimized 2D polylines: 0=old format 2=always optimized |  |
| `REGENMODE` | 1 |  | Controls automatic drawing regeneration: 0=manual (REGEN required) 1=automatic |  |
| `SCREENSIZE` | 942.0000,534.0000 | RO | Stores the current viewport size in pixels as X,Y | Read-only. |
| `THICKNESS` | 0.0000 |  | Sets the current 3D thickness for new objects |  |
| `UCSAXISANG` | 90 |  | Stores the default rotation angle when rotating UCS around an axis |  |
| `UCSBASE` | — |  | Stores the UCS name defining the origin and orientation of orthographic UCS settings |  |
| `UCSFOLLOW` | 0 |  | Generates a plan view when switching UCS: 0=off 1=on |  |
| `UCSICON` | 3 |  | Controls UCS icon display: 0=off 1=on 2=display at origin when possible |  |
| `UCSNAME` | — | RO | Stores the name of the current coordinate system for the current viewport | Read-only. |
| `UCSORG` | 0.0000,0.0000,0.0000 | RO | Stores the origin point of the current UCS for the current viewport | Read-only. |
| `UCSVIEW` | 1 |  | Determines whether the current UCS is saved with a named view: 0=no 1=yes |  |
| `UCSVP` | 1 |  | Determines whether the UCS in viewports remains fixed: 0=changes with active VP 1=fixed |  |
| `UCSXDIR` | 1.0000,0.0000,0.0000 | RO | Stores the X direction of the current UCS for the current viewport | Read-only. |
| `UCSYDIR` | 0.0000,1.0000,0.0000 | RO | Stores the Y direction of the current UCS for the current viewport | Read-only. |
| `WORLDVIEW` | 1 |  | Determines whether 3DORBIT/VPOINT input is relative to WCS (1) or current UCS (0) |  |
| `ZOOMFACTOR` | 60 |  | Controls the incremental change in zoom per IntelliMouse wheel action (3-100) |  |

### Editing controls (16)

| Variable | Default | RO | Description | Notes |
|---|---|---|---|---|
| `ARRAYEDITSTATE` | OFF | RO | Indicates whether an array object is currently being edited | Read-only status flag. |
| `CHAMFERA` | 0.0000 |  | Sets the first chamfer distance |  |
| `CHAMFERB` | 0.0000 |  | Sets the second chamfer distance |  |
| `CHAMFERC` | 0.0000 |  | Sets the chamfer length (when CHAMMODE=1) |  |
| `CHAMFERD` | 0 |  | Sets the chamfer angle (when CHAMMODE=1) |  |
| `CHAMMODE` | 0 |  | Sets the chamfer input method: 0=two distances 1=length and angle |  |
| `DRAWORDERCTL` | 3 |  | Controls default draw order for new objects (0-3) | 0=none 1=inherit from above 2=send below 3=send above. |
| `EDGEMODE` | 0 |  | Controls how TRIM and EXTEND determine cutting boundaries: 0=no extension 1=extend |  |
| `FILLETRAD` | 0.0000 |  | Stores the current fillet radius |  |
| `MIRRTEXT` | 0 |  | Controls how MIRROR reflects text: 0=mirror text characters 1=keep text readable | Set to 1 to keep text reading left-to-right after a MIRROR operation. Set to 0 for a true mirror. |
| `OFFSETDIST` | -1.0000 |  | Sets the default offset distance (negative value = Through mode) |  |
| `OFFSETGAPTYPE` | 0 |  | Controls polyline gap handling during OFFSET: 0=extend segments 1=fillet 2=chamfer |  |
| `PROJECTNAME` | — |  | Assigns a project name to the current drawing for xref path searching |  |
| `PROJMODE` | 1 |  | Sets the Projection mode for TRIM/EXTEND: 0=true 3D 1=current UCS plane 2=view plane |  |
| `TRIMMODE` | 1 |  | Controls whether CHAMFER/FILLET trims edges: 0=no trim 1=trim selected edges |  |
| `UNDOCTL` | 53 | RO | Stores bit-code indicating the state of the UNDO Auto and Control options | Read-only. |

### Files, program, environment, system (37)

| Variable | Default | RO | Description | Notes |
|---|---|---|---|---|
| `ACADLSPASDOC` | 0 |  | Controls whether acad.lsp loads into every drawing (1) or only the first drawing opened (0) | 0=first drawing only; 1=every drawing. Set to 0 in large batch runs to skip per-drawing LISP loading overhead. |
| `ACADPREFIX` | C:\Users\<user>\Ap | RO | Stores the directory path specified by the ACAD environment variable | Read-only informational path variable. |
| `ACADVER` | 25.1 | RO | Stores the AutoCAD version number string (e.g. 24.0 for AutoCAD 2024) | Use (getvar "ACADVER") in LISP to detect version and branch accordingly. Read-only. |
| `AUDITCTL` | 0 |  | Controls whether AUDIT creates an audit report (.ADT) file: 0=no 1=yes |  |
| `CDATE` | 20261218.06021500 | RO | Stores the calendar date and time as a real number in YYYYMMDD.HHMMSSnn format | Use (getvar "CDATE") in LISP for date-stamping. More readable than DATE (which is Julian). |
| `CMDACTIVE` | 5 | RO | Stores a bit-code indicating whether a command, script, or dialog is currently active | Useful in LISP to detect script state. Read-only. |
| `CMDDIA` | 1 |  | Controls PLOT and HATCH dialog display: 0=suppress dialog 1=show dialog | In modern AutoCAD use -PLOT and -HATCH instead. CMDDIA has inconsistent behavior in AutoCAD 2000+. |
| `CMDECHO` | 1 |  | Controls whether AutoCAD echoes prompts during AutoLISP (command) calls: 0=suppress 1=echo | CRITICAL: Set to 0 at the start of LISP routines to prevent command-line clutter during unattended runs. Also provides a significant spee… |
| `CMDNAMES` | SETVAR | RO | Displays the names of the currently active and transparent commands | Read-only. |
| `COPYMODE` | 0 |  | Controls whether COPY repeats automatically: 0=repeat until Esc 1=single copy only |  |
| `DATE` | 2461393.25156250 | RO | Stores the current date and time as a Julian real number | Use CDATE for a more human-readable format. Read-only. |
| `DBMOD` | 4 | RO | Indicates drawing modification status (bit-code; 1=entity database modified) | Use (getvar "DBMOD") in LISP to check whether the drawing has unsaved changes. |
| `DWGCHECK` | 1 |  | Determines whether a drawing was last edited by a non-AutoCAD product |  |
| `DWGCODEPAGE` | ANSI_1252 | RO | Stores the same value as SYSCODEPAGE (backward compatibility) | Read-only. |
| `DWGNAME` | Drawing1.dwg | RO | Stores the drawing file name as entered by the user (without path) | Use (getvar "DWGNAME") to get the current file name during batch processing. |
| `DWGPREFIX` | C:\ProgramData\hermes\ | RO | Stores the drive and directory path of the current drawing | Use (getvar "DWGPREFIX") to build full file paths during batch runs. |
| `DWGTITLED` | 0 | RO | Indicates whether the current drawing has been named: 0=no 1=yes | Read-only. |
| `EXPERT` | 0 |  | Suppresses warning and confirmation prompts: higher values suppress more dialogs | CRITICAL for unattended scripting. 0=all prompts shown. 1=suppresses 'About to regen?' and layer-off warnings. 2=also suppresses PURGE co… |
| `FILEDIA` | 0 |  | Suppresses file dialog boxes: 0=no dialogs (use command-line filename) 1=show dialogs | CRITICAL: the most important scripting variable. Set to 0 before any command that opens a file dialog: SAVEAS, EXPORT, IMPORT, ACISIN, AC… |
| `ISAVEBAK` | 1 |  | Controls whether a .bak backup file is created during incremental saves: 0=no 1=yes |  |
| `ISAVEPERCENT` | 50 |  | Determines wasted space tolerance in a drawing file before a full save is forced (0-100) |  |
| `LASTPROMPT` | LASTANGLE         0    | RO | Stores the last string echoed to the command line | Read-only. |
| `LOGFILEMODE` | 0 |  | Specifies whether text window contents are written to a log file: 0=no 1=yes |  |
| `LOGFILEPATH` | c:\programdata\hermes\ |  | Specifies the path for log files for all drawings in a session |  |
| `LOGINNAME` | <user> | RO | Displays the user's login name as configured when AutoCAD was loaded | Use (getvar "LOGINNAME") to identify the current user for audit logging in LISP routines. Read-only. |
| `PLATFORM` | Microsoft Windows NT V | RO | Indicates which platform of AutoCAD is in use (e.g. Windows) | Use (getvar "PLATFORM") to detect the runtime platform. Read-only. |
| `PROXYGRAPHICS` | 1 |  | Controls whether proxy object images are saved in the drawing: 0=no 1=yes |  |
| `PROXYSHOW` | 1 |  | Controls display of proxy objects: 0=do not show 1=show all 2=bounding box only |  |
| `SAVEFILE` | — | RO | Stores the current auto-save file name | Read-only. |
| `SAVEFILEPATH` | C:\Users\NIGHTM~1\AppD |  | Specifies the path to the directory for all automatic save files |  |
| `SAVENAME` | — | RO | Stores the file name and path of the current drawing after the last save | Read-only. |
| `SAVETIME` | 10 |  | Sets the automatic save interval in minutes (0=disable auto-save) |  |
| `TDCREATE` | 2461393.25156250 | RO | Stores the local date and time the drawing was created (Julian real number) | Read-only. |
| `TDINDWG` | 0.00001157 | RO | Stores the total editing time accumulated in the drawing (Julian real number) | Read-only. |
| `TDUPDATE` | 2461393.25156250 | RO | Stores the local date and time of the last update or save (Julian real number) | Read-only. |
| `TDUSRTIMER` | 0.00000000 | RO | Stores the user-elapsed timer (can be reset by setting to 0) |  |
| `TEMPPREFIX` | C:\Users\NIGHTM~1\AppD | RO | Contains the directory name for temporary files | Read-only; set by ACAD environment variable or Options. |

### Other (90)

| Variable | Default | RO | Description | Notes |
|---|---|---|---|---|
| `AFLAGS` | 16 |  | Sets attribute flags for ATTDEF (bit-code: 1=invisible 2=constant 4=verify 8=preset) |  |
| `ANGBASE` | 0 |  | Sets the base angle 0 with respect to the current UCS (in radians) |  |
| `ANGDIR` | 0 |  | Sets positive angle direction: 0=counter-clockwise 1=clockwise |  |
| `AREA` | 0.0000 | RO | Stores the last area computed by AREA, LIST, or DBLIST | Read-only result of the last AREA command. |
| `AUNITS` | 0 |  | Sets units for angles: 0=decimal degrees 1=deg/min/sec 2=grads 3=radians 4=surveyor |  |
| `AUPREC` | 0 |  | Sets number of decimal places for angular units display (0-8) |  |
| `BACKZ` | 0.0000 | RO | Stores the back clipping plane offset from the target plane for the current viewport | Read-only viewport property. |
| `CECOLOR` | BYLAYER |  | Sets the color of new objects | Accepts color numbers (1-255) or BYLAYER / BYBLOCK. |
| `CIRCLERAD` | 0.0000 |  | Sets the default circle radius (0=no default) |  |
| `CMLJUST` | 0 |  | Specifies multiline justification: 0=top 1=middle 2=bottom |  |
| `CMLSCALE` | 1.0000 |  | Controls the overall width of a multiline object |  |
| `CMLSTYLE` | STANDARD |  | Sets the current multiline style name |  |
| `COORDS` | 1 |  | Controls when coordinates update on the status line: 0=static 1=continuous 2=polar |  |
| `CPROFILE` | <<Unnamed Profile>> | RO | Stores the name of the current user profile | Read-only. |
| `CTAB` | Model |  | Returns the name of the current Model or Layout tab | Use (getvar "CTAB") in LISP to determine if the script is in model space or a named layout. |
| `CURSORSIZE` | 5 |  | Determines crosshair size as a percentage of the screen (1-100) |  |
| `CVPORT` | 2 |  | Sets the identification number of the current viewport |  |
| `DCTMAIN` | enu |  | Displays the file name of the current main spelling dictionary |  |
| `DIASTAT` | 1 | RO | Stores the exit method of the last dialog box: 0=Cancel 1=OK | Read-only. |
| `DISTANCE` | 0.0000 | RO | Stores the distance computed by the last DIST command | Read-only result of last DIST. |
| `DONUTID` | 0.5000 |  | Default inside diameter of a donut |  |
| `DONUTOD` | 1.0000 |  | Default outside diameter of a donut |  |
| `DRAGMODE` | 2 |  | Controls how dragged objects are displayed: 0=off 1=on when you enter DRAG 2=auto | Still in AutoCAD 2026. Default 2 (auto); rarely needs changing in scripts. |
| `EXPLMODE` | 1 |  | Controls whether EXPLODE supports non-uniformly scaled blocks: 0=no 1=yes |  |
| `FILLMODE` | 1 |  | Specifies whether hatches and wide polylines are filled: 0=off 1=on |  |
| `FONTALT` | simplex.shx |  | Specifies the alternate font used when a specified font cannot be found |  |
| `FONTMAP` | C:\Users\<user>\Ap |  | Specifies the font mapping file path |  |
| `FRONTZ` | 0.0000 | RO | Stores the front clipping plane offset from the target plane for the current viewport | Read-only viewport property. |
| `HIGHLIGHT` | 1 |  | Controls object highlighting on selection: 0=off 1=on |  |
| `HYPERLINKBASE` | — |  | Specifies the base path used for all relative hyperlinks in the drawing |  |
| `IMAGEHLT` | 0 |  | Controls whether the entire raster image or only its frame is highlighted: 0=frame 1=full |  |
| `INDEXCTL` | 0 |  | Controls layer and spatial index creation: 0=none 1=layer 2=spatial 3=both |  |
| `INSNAME` | — |  | Sets a default block name for INSERT |  |
| `LASTANGLE` | 0 | RO | Stores the end angle of the last arc entered | Read-only. |
| `LASTPOINT` | 0.0000,0.0000,0.0000 |  | Stores the last point entered (can be referenced as @ in commands) |  |
| `LATITUDE` | 37.7950 |  | Specifies the geographic latitude of the drawing in decimal degrees | Used for solar studies and geographic location features. |
| `LENSLENGTH` | 50.0000 |  | Stores the lens length in millimeters for perspective viewing in the current viewport | Read-only. |
| `LOCALE` | EN | RO | Displays the ISO language code of the current AutoCAD version | Read-only. |
| `LONGITUDE` | -122.3940 |  | Specifies the geographic longitude of the drawing in decimal degrees | Used for solar studies and geographic location features. |
| `LUNITS` | 2 |  | Sets linear units: 1=scientific 2=decimal 3=engineering 4=architectural 5=fractional |  |
| `LUPREC` | 4 |  | Sets the number of decimal places for linear units display (0-8) |  |
| `MAXACTVP` | 64 |  | Sets the maximum number of simultaneously active viewports (2-64) |  |
| `MAXSORT` | 1000 |  | Maximum number of symbol names sorted by listing commands |  |
| `MBUTTONPAN` | 1 |  | Controls third button or wheel behavior: 0=defined by menu 1=pan |  |
| `MEASUREINIT` | 0 |  | Sets the initial drawing units for new drawings: 0=English (imperial) 1=metric |  |
| `MEASUREMENT` | 0 |  | Sets drawing units for the current drawing: 0=English 1=metric |  |
| `MENUBAR` | 0 |  | Controls whether the classic menu bar is displayed: 0=hidden 1=shown | Added when the Ribbon replaced the menu bar. Set to 1 to restore the traditional menu bar. |
| `MODEMACRO` | — |  | Displays a custom text string on the status line |  |
| `MSOLESCALE` | 1.0000 |  | Controls how OLE objects are scaled when inserted into model space |  |
| `NOMUTT` | 0 |  | Suppresses message display during operations: 0=show messages 1=suppress | CRITICAL: Set to 1 to suppress repetitive warnings and status messages during large scripted batch runs. |
| `OBJECTISOLATIONMODE` | 0 |  | Controls whether object isolation persists after saving and reopening: 0=no 1=yes |  |
| `PDMODE` | 0 |  | Controls how point objects are displayed (0-99 bit-code) |  |
| `PDSIZE` | 0.0000 |  | Sets the display size for point objects |  |
| `PERIMETER` | 0.0000 | RO | Stores the last perimeter value computed by AREA, LIST, or DBLIST | Read-only. |
| `PLQUIET` | 0 |  | Controls optional dialogs for batch plotting/scripts: 0=show dialogs 1=suppress and log errors | CRITICAL: Set to 1 during unattended batch plotting. Suppresses non-fatal error dialogs that would otherwise pause an overnight run indef… |
| `POLYSIDES` | 4 |  | Sets the default number of sides for POLYGON (3-1024) |  |
| `PSTYLEMODE` | 1 | RO | Indicates the plot style mode of the current drawing: 0=named plot styles (STB) 1=color-dependent plot styles (CTB) | Read-only. Use CONVERTPSTYLES to switch a drawing between modes. Check with (getvar "PSTYLEMODE") before a batch plot that assumes CTB fi… |
| `PSVPSCALE` | 0.00000000 |  | Sets the view scale factor for all newly created floating viewports |  |
| `QTEXTMODE` | 0 |  | Controls quick text mode: 0=normal display 1=bounding boxes only (faster regen) |  |
| `RIBBONSTATE` | 0 | RO | Reports whether the ribbon is open (1) or closed (0) | Read-only. Use (getvar "RIBBONSTATE") in LISP to detect ribbon state. |
| `RTDISPLAY` | 1 |  | Controls display of raster images during real-time ZOOM/PAN: 0=bounding box only 1=full raster |  |
| `SHADEDGE` | 3 |  | Controls edge shading in rendering: 0=faces shaded no edges 1=faces filled no edges 2=faces+edges 3=outlined |  |
| `SHADEDIF` | 70 |  | Sets ratio of diffuse to ambient light in rendering (0-100) |  |
| `SHORTCUTMENU` | 11 |  | Controls whether context menus are available in the drawing area (bit-code) |  |
| `SKETCHINC` | 0.1000 |  | Sets the record increment for SKETCH |  |
| `SKPOLY` | 0 |  | Controls whether SKETCH generates lines (0) or polylines (1) |  |
| `SORTENTS` | 127 |  | Controls object sort order operations (bit-code) |  |
| `SPLINESEGS` | 8 |  | Sets number of line segments generated per spline-fit polyline |  |
| `SPLINETYPE` | 6 |  | Sets curve type for PEDIT Spline: 5=quadratic B-spline 6=cubic B-spline |  |
| `SURFTAB1` | 6 |  | Sets number of tabulations for RULESURF and TABSURF |  |
| `SURFTAB2` | 6 |  | Sets mesh density in the N direction for REVSURF and EDGESURF |  |
| `SURFU` | 6 |  | Sets surface density for PEDIT Smooth in the M direction |  |
| `SURFV` | 6 |  | Sets surface density for PEDIT Smooth in the N direction |  |
| `SYSCODEPAGE` | ANSI_1252 | RO | Indicates the system code page specified in acad.xmf | Read-only. |
| `TOOLTIPS` | 1 |  | Controls display of tooltips: 0=off 1=on |  |
| `TREEDEPTH` | 3020 |  | Specifies the maximum depth of the spatial index tree |  |
| `TSPACEFAC` | 1.0000 |  | Controls multiline text line spacing as a factor of text height |  |
| `TSPACETYPE` | 1 |  | Controls type of line spacing in multiline text: 1=at-least 2=exactly |  |
| `TSTACKALIGN` | 1 |  | Controls vertical alignment of stacked text (0-2) |  |
| `TSTACKSIZE` | 70 |  | Controls stacked text height as a percentage of current text height |  |
| `UNITMODE` | 0 |  | Controls display format for fractional and surveyor units |  |
| `VIEWCTR` | 21.3202,11.2227,0.0000 | RO | Stores the center of view in the current viewport | Read-only. |
| `VIEWSIZE` | 25.4016 | RO | Stores the height of the view in the current viewport | Read-only. |
| `VIEWTWIST` | 0 | RO | Stores the view twist angle for the current viewport | Read-only. |
| `VISRETAIN` | 1 |  | Controls xref-dependent layer property overrides: 0=discarded on reload 1=saved | Set to 1 to preserve xref layer color, linetype, and visibility overrides between sessions. |
| `WMFBKGND` | OFF |  | Controls Windows Metafile output background: 0=transparent 1=opaque white |  |
| `WORLDUCS` | 1 | RO | Indicates whether the current UCS is the same as WCS: 0=no 1=yes | Read-only. |
| `WRITESTAT` | 1 | RO | Indicates whether the drawing file can be written: 0=read-only 1=writable | Use (getvar "WRITESTAT") in LISP to check if the file can be saved before attempting QSAVE. Read-only. |
| `XEDIT` | 1 |  | Controls whether the current drawing can be edited in-place when referenced: 0=no 1=yes |  |
| `XFADECTL` | 70 |  | Controls fading intensity percentage for references being edited in-place (0-90) |  |

---
332 sysvars listed with descriptions; the other 706 are in `data/sysvars.tsv` (name, default, readonly, type) — query them with `scripts/acad_lookup.py --sysvar`.
