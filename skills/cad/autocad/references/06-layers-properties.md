# 06 — Layers, Linetypes, Lineweights and Object Properties

Everything that controls *how* geometry looks: the layer system, ACI/truecolor, linetypes and their scale variables, lineweights, layer tools/states, transparency, and per-object property editing.

"Verified" notes were re-checked on AutoCAD 2026 (R25.1) via `accoreconsole.exe` and `probe/wf1.lsp`. Both `acadiso.dwt` and `acad.dwt` ship with exactly one layer (`0`, color 7, linetype `Continuous`) and one linetype (`Continuous`); `Defpoints` appears once dimensions exist.

---

## 1. Layer system

Every entity stores a layer name (DXF group 8) and inherits colour, linetype, lineweight, transparency and plot flag from that layer unless overridden. Fresh template layer record (verified):

```
((0 . "LAYER") (2 . "0") (70 . 0) (62 . 7) (6 . "Continuous"))
```

DXF LAYER codes: `2` name, `70` flags (1 frozen, 4 locked, …), `62` ACI colour (negative = layer Off), `6` linetype, `370` lineweight in 1/100 mm (-3 = Default), `290` plot flag, `420` truecolor, `440` transparency.

- Layer `0` and `Defpoints` cannot be deleted; `Defpoints` never plots. Current layer cannot be frozen (verified: `Cannot freeze layer "TEST-A".  It is the CURRENT layer.`).
- Layer names: up to 255 chars; avoid `< > / \ " : ; ? * | , = \``. Wildcards (`A-*`) and comma lists (`A-WALL,A-DOOR`) are accepted wherever a "name list" is prompted.
- Xref-dependent layers can only be overridden in the host drawing (see `VISRETAIN`).

### 1.1 LAYER vs -LAYER

| Command | What it does | Notes |
|---|---|---|
| `LAYER` (`LA`, `DDLMODES`) | Layer Properties Manager dialog | New layer, filter tree, layer states, freeze/lock/plot/transparency columns; Dialog; use `-LAYER` in scripts |
| `-LAYER` (`-LA`) | Full layer management from the command line | Scriptable; loops until an empty line (verified) |
| `CLASSICLAYER` / `LAYERCLOSE` | Legacy dialog / close the manager | |
| `VPLAYER` | Per-viewport layer visibility in layouts | console OK |
| `LAYERSTATE` (`LAS`, `LMAN`) | Layer States Manager | |
| `LAYERSTATESAVE` | Saves a named layer state directly | |
| `LAYLOCKFADECTL` | Fade % for objects on locked layers (default 50) | Set 0 to disable fading |

Verified `-LAYER` prompt (AutoCAD 2026, English). Note the capitalised shortcut letters (`TR`, `LO`, `stA`, `rE`, `P`, `LT`, `LW`):

```
Command: -LAYER

Current layer:  "0"
Enter an option [?/Make/Set/New/Rename/ON/OFF/Color/Ltype/LWeight/TRansparency/MATerial/Plot/Freeze/Thaw/LOck/Unlock/stAte/Description/rEconcile/Xref]:
```

### 1.2 -LAYER option → sub-prompt map (all verified in the 2026 console)

| Option | Sub-prompt(s) → example input |
|---|---|
| `?` | `Enter layer name(s) to list <*>: *` → prints layer table, returns to option prompt |
| `M` Make | `Enter name for new layer (becomes the current layer) <0>:` → `M` `A-WALL` |
| `N` New | `Enter name list for new layer(s):` → creates layers, current layer unchanged |
| `S` Set | `Enter layer name to make current or <select object>:` → `S` `A-WALL` |
| `R` Rename | old name, then `Enter new layer name:` |
| `ON` / `OFF` | `Enter name list of layer(s) to turn on/off:` |
| `C` Color | `New color [Truecolor/COlorbook] :` → ACI number/name, or `T` → `Red,Green,Blue:` → `C` `7` `A-WALL` · `C` `T` `255,0,0` `A-WALL` |
| `LT` Ltype | `Enter loaded linetype name or [?] <Continuous>:` then `Enter name list of layer(s) for linetype "X" <current>:` → `LT` `CENTER` `A-WALL` |
| `LW` LWeight | `Enter lineweight (0.0mm - 2.11mm):` then `Enter name list of layers(s) for lineweight 0.35mm <current>:` → `LW` `0.50` `A-WALL` |
| `TR` TRansparency | `Enter transparency value (0-90):` then `Enter name list of layer(s) for transparency 50% <current>:` → `TR` `50` `A-WALL` |
| `MATerial` | assigns a material to layers |
| `P` Plot | `Enter a plotting preference [Plot/No plot] <Plot>:` then `Enter layer name(s) for this plot preference <current>:` → `P` `N` `A-ANNO-NPLT` |
| `F` Freeze / `T` Thaw | `Enter name list of layer(s) to freeze or <select objects>:` / `Enter name list of layer(s) to thaw:` |
| `LO` LOck / `U` Unlock | `Enter name list of layer(s) to lock or <select objects>:` / `...to unlock...` |
| `stAte` | `Enter an option [?/Save/Restore/Edit/Name/Delete/Import/EXport]:` → `Sa` → `Enter new layer state name:` → `Enter states to change [On/Frozen/Lock/Plot/Newvpfreeze/Color/lineType/lineWeight/TRansparency/plotStyle]:` (blank = all) |
| `D` Description | `Enter layer description:` then `Enter name list of layer(s) to apply description or <select objects>:  <*>: ` → `D` `Exterior walls` `A-WALL` |
| `rEconcile` | restores off/frozen state saved in a previous session |
| `Xref` | overrides for xref-dependent layers |
| *(empty line)* | leaves `-LAYER` |

`-LAYER ? *` on a fresh metric drawing prints:

```
    Layer name        State          Color         Linetype     Lineweight
------------------ ----------- ------------------ ------------ ------------
"0"                on       -P   7 (white)        "Continuous"   Default
```

The `-P` flag = plotting enabled.

### 1.3 Example: layer creation and extras (verified)

```
Command: -LAYER
Enter an option [?/Make/Set/New/Rename/ON/OFF/Color/Ltype/LWeight/TRansparency/MATerial/Plot/Freeze/Thaw/LOck/Unlock/stAte/Description/rEconcile/Xref]: M
Enter name for new layer (becomes the current layer) <0>: A-WALL
Enter an option [...]: C
New color [Truecolor/COlorbook] : 7
Enter name list of layer(s) for color 7 (white) <A-WALL>: A-WALL
Enter an option [...]: LW
Enter lineweight (0.0mm - 2.11mm): 0.50
Enter name list of layers(s) for lineweight 0.50mm <A-WALL>: A-WALL
Enter an option [...]:
```

LISP equivalent (verified, `probe/wf1.lsp`; log lines 2–19 `OK`):

```lisp
(setvar "FILEDIA" 0) (setvar "OSMODE" 0)
(vl-cmdf "_.-LINETYPE" "_L" "CENTER,DASHED,HIDDEN" "" "")
(vl-cmdf "_.-LAYER" "_M" "A-WALL" "_C" "7" "A-WALL" "_LW" "0.50" "A-WALL" "")
(vl-cmdf "_.-LAYER" "_S" "A-WALL" "")
```

Description, no-plot and transparency in one pass (verified prompts: `Enter transparency value (0-90): 50`, `Enter a plotting preference [Plot/No plot] <Plot>: N`, `Enter layer description: Test layer description`). Truecolor (verified; listing then shows `255,0,0` in the Color column):

```
Enter an option [...]: C
New color [Truecolor/COlorbook] : T
Red,Green,Blue: 255,0,0
Enter name list of layer(s) for color 255,0,0 <TC-A>: TC-A
```

Typical office set: `A-WALL` 7/0.50, `A-DOOR` 3/0.25, `A-FURN` 6/DASHED/0.18, `A-HATCH` 8/0.09, `A-TEXT` 2/0.18, `A-DIMS` 4/0.18, `A-ANNO-NPLT` 7/Plot **No**.

---

## 2. Current-property system variables

Defaults verified in the acadiso.dwt core console (`data/sysvars.tsv`):

| Sysvar | Default | Meaning |
|---|---|---|
| `CLAYER` | `0` | Current layer for new objects |
| `CECOLOR` | `BYLAYER` | `BYLAYER`, `BYBLOCK`, name (`red`), ACI `1–255`, or truecolour `"R,G,B"` |
| `CELTYPE` | `BYLAYER` | `BYLAYER`, `BYBLOCK`, or a loaded linetype name |
| `CELWEIGHT` | `-1` | 1/100 mm; `-1` BYLAYER, `-2` BYBLOCK |
| `CETRANSPARENCY` | `ByLayer` | `ByLayer`, `ByBlock`, `0`–`90` |
| `CELTSCALE` | `1.0` | Per-object linetype scale multiplier |
| `LTSCALE` / `PSLTSCALE` / `MSLTSCALE` | `1.0` / `1` / `1` | See §4.4 |
| `LWDISPLAY` | `OFF` | Show lineweights on screen (plotting unaffected) |
| `LWDEFAULT` | `25` | Default lineweight = 0.25 mm |
| `LWUNITS` | `1` | 0 = inches, 1 = millimetres |
| `TRANSPARENCYDISPLAY` | `1` | Display transparency on screen |
| `SETBYLAYERMODE` | `255` | Properties reset by `SETBYLAYER` |
| `DRAWORDERCTL` | `3` | Default draw order of new objects |
| `VISRETAIN` | `1` | Keep xref layer overrides on reload |

Verified: `(setvar "CELTYPE" "BYLAYER")`, `(setvar "CECOLOR" "BYLAYER")`, `(setvar "CETRANSPARENCY" "ByLayer")`, `(setvar "CELWEIGHT" -1)` all accept those values.

### 2.1 BYLAYER / BYBLOCK

| Property | BYLAYER | BYBLOCK |
|---|---|---|
| Colour | DXF 62 = 256, `BYLAYER` | DXF 62 = 0; takes the containing block reference's colour |
| Linetype | `BYLAYER` | `BYBLOCK`; inherits from the reference |
| Lineweight | DXF 370 = -1, `CELWEIGHT -1` | `-2`, DXF 370 = -2 |
| Transparency | `ByLayer` | `ByBlock` |

- BYBLOCK only has meaning **inside a block definition**: at insert time those objects take the insert's properties. Outside a block, BYBLOCK draws as white/black, Continuous, default weight.
- Objects inside a block **on layer 0** with BYLAYER properties adopt the layer (colour/ltype/lweight) of the INSERT. Objects on any other layer keep that layer's properties regardless of the insert. This is how symbols (door blocks, tags) inherit current-layer settings.

---

## 3. Colours

### 3.1 AutoCAD Color Index (ACI 1–255)

| Index | Colour | Notes |
|---|---|---|
| 1 / 2 / 3 | Red / Yellow / Green | |
| 4 / 5 / 6 | Cyan / Blue / Magenta | |
| 7 | White / Black | White on dark background, black on light; default drawing colour |
| 8 / 9 | Dark grey / Light grey | RGB 128,128,128 / 192,192,192 |
| 10–249 | 24 hues × 10 shades | 10–19 reds, 20–29 orange-reds, … brighter within each decade |
| 250–255 | Greys | 250 darkest (≈51,51,51) → 255 white |

Colour names `red, yellow, green, cyan, blue, magenta, white` are accepted where an ACI number is (`-LAYER C 1 A-WALL` echoes `color 1 (red)` — verified). With a colour-dependent plot style table (CTB; `PSTYLEMODE=1`, the default) each ACI maps to a plotted pen colour/weight, so CTB workflows keep ACI colours meaningful instead of using truecolour.

### 3.2 Truecolor and color books

- Truecolor = 24-bit RGB (`255,0,0` pure red). Entry is always `R,G,B`: `-LAYER` → `C` → `T` → `255,0,0` (verified); dialog Color drop-down → *True Color* tab (RGB/HSL) or hex `#RRGGBB`; object overrides via Properties or `CHPROP C`.
- Truecolour objects need named plot styles (STB) to plot as truecolour; with CTB they are not remapped by ACI.
- Color books: `-LAYER` → `C` → `CO` (COlorbook) → DIC, PANTONE, RAL (Classic/Design/Effect) or AutoCAD `acad.aco`. A color-book colour stores the book name (DXF 430) plus a nearest-ACI fallback; use it for brand-ink matching.

---

## 4. Linetypes

| Command | What it does | Notes |
|---|---|---|
| `LINETYPE` (`LT`, `LTYPE`, `DDLTYPE`) | Linetype Manager: load, current, details | Dialog |
| `-LINETYPE` (`-LT`, `-LTYPE`) | CLI: options `?/Create/Load/Set` (verified) | Scriptable |
| `LTSCALE` (`LTS`) | Global linetype scale factor | default 1.0 |
| `CELTSCALE` | Per-object scale — set via `SETVAR` | no command entry in 2026 catalogue |
| `MKLTYPE` | Express Tool: linetype from selected objects | GUI, absent from console |

Verified load from `acadiso.lin` (59 metric linetypes; `acad.lin` has 45 imperial ones):

```
Command: -LINETYPE

Current line type:  "ByLayer"
Enter an option [?/Create/Load/Set]: L

Enter linetype(s) to load: CENTER,DASHED,HIDDEN
Enter name of linetype file to search <acadiso.lin>:

Linetype "CENTER" loaded.
Linetype "DASHED" loaded.
Linetype "HIDDEN" loaded.

Enter an option [?/Create/Load/Set]:
```

Set (verified; returns to the option loop, blank line exits):

```
Command: -LINETYPE
Enter an option [?/Create/Load/Set]: S
Specify linetype name or [?] <ByLayer>: CENTER
Enter an option [?/Create/Load/Set]:
```

A layer can only reference loaded linetypes: `-LAYER LT` prompts `Enter loaded linetype name or [?]`.

### 4.1 Definitions in `acadiso.lin` (from `data/linetypes.tsv`)

Format: `*NAME,description` then an `A,` item list; positive = dash, negative = gap, `0` = dot, in mm at `LTSCALE=1`.

| Linetype | Description | Pattern |
|---|---|---|
| `BORDER` | Border __ __ . __ __ . | `A, 12.7, -6.35, 12.7, -6.35, 0, -6.35` |
| `BORDER2` / `BORDERX2` | half / double | `A, 6.35, -3.175, 6.35, -3.175, 0, -3.175` / `A, 25.4, -12.7, 25.4, -12.7, 0, -12.7` |
| `CENTER` | Center ____ _ ____ _ | `A, 31.75, -6.35, 6.35, -6.35` |
| `CENTER2` / `CENTERX2` | .5x / 2x | `A, 19.05, -3.175, 3.175, -3.175` / `A, 63.5, -12.7, 12.7, -12.7` |
| `DASHED` | Dashed __ __ __ | `A, 12.7, -6.35` |
| `DASHED2` / `DASHEDX2` | .5x / 2x | `A, 6.35, -3.175` / `A, 25.4, -12.7` |
| `HIDDEN` | Hidden __ __ __ | `A, 6.35, -3.175` |
| `HIDDEN2` / `HIDDENX2` | .5x / 2x | `A, 3.175, -1.5875` / `A, 12.7, -6.35` |
| `DOT` | Dot . . . | `A, 0, -6.35` |
| `PHANTOM` | Phantom ______ __ __ | `A, 31.75, -6.35, 6.35, -6.35, 6.35, -6.35` |
| `ACAD_ISO02W100` | ISO dash | `A,12,-3` |
| `ACAD_ISO04W100` | ISO long-dash dot | `A,24,-3,0,-3` |
| `ACAD_ISO07W100` | ISO dot | `A,0,-3` |
| `ACAD_ISO10W100` | ISO dash dot | `A,12,-3,0,-3` |
| `FENCELINE1` | Fenceline circles | `A,6.35,-2.54,[CIRC1,ltypeshp.shx,x=-2.54,s=2.54],-2.54,25.4` |
| `HOT_WATER_SUPPLY` | ---- HW ---- HW ---- | `A,12.7,-5.08,["HW",STANDARD,S=2.54,U=0.0,X=-2.54,Y=-1.27],-5.08` |
| `GAS_LINE` | ----GAS----GAS---- | `A,12.7,-5.08,["GAS",STANDARD,S=2.54,U=0.0,X=-2.54,Y=-1.27],-6.35` |
| `ZIGZAG` | Zig zag /\/\/\ | `A,.00254,-5.08,[ZIG,ltypeshp.shx,x=-5.08,s=5.08],-10.16,[ZIG,...,r=180,...],-5.08` |

Complex linetypes embed `[SHAPE,file.shx,x=,y=,s=,r=]` or `["TEXT",style,S=,U=,X=,Y=,R=]`; the SHX/text style must exist. `acadiso.lin` patterns are metric: loading them into an inch drawing (`MEASUREMENT 0`, `INSUNITS 1`) gives huge dashes and vice versa.

### 4.2 Creating a custom linetype

File syntax (exactly what AutoCAD writes):

```
;; custom.lin
*MYDASH,My custom dash
A,12,-6
*GLDASH,Gold long dash with gap
A,25,-10,0,-10
```

Command-line creation (verified end-to-end in the 2026 console; enter the pattern **without** `A,` — AutoCAD prepends it):

```
Command: -LINETYPE
Enter an option [?/Create/Load/Set]: C
Enter name of linetype to create: MYDASH
Enter linetype file name for new linetype definition <...\support\acadiso.lin>: C:/ProgramData/hermes/autocad/out/custom.lin
Creating new file
Descriptive text: My custom dash
Enter linetype pattern (on next line):
   12,-6
New linetype definition saved to file.
Enter an option [?/Create/Load/Set]:
```

The file then holds `*MYDASH,My custom dash` / `A,12,-6`. Load with `-LINETYPE L MYDASH` (the file prompt defaults to the last `.lin` used — verified: `Linetype "MYDASH" loaded.`), or give the path: `-LINETYPE L MYDASH C:/path/custom.lin`.

### 4.3 Linetype scale

Displayed pattern = pattern value × `LTSCALE` × per-object scale (DXF 48, set at creation from `CELTSCALE`) × annotation/viewport scaling.

| Variable | Effect |
|---|---|
| `LTSCALE` | Global multiplier for every linetype; run `REGEN` if existing objects do not refresh. |
| `CELTSCALE` | Multiplier applied when the object is created. Existing object scale is edited with `CHPROP` → `ltScale` or Properties → Linetype scale. |
| `PSLTSCALE` | 1 (default): paper-space/viewport linetypes are scaled by the viewport scale so dashes look the same at any plot scale. 0: pattern scaled by layout units — usual cause of "solid" or huge dashes in viewports. |
| `MSLTSCALE` | 1 (default): model-space linetypes scale with the annotation scale (`CANNOSCALE`); 0: raw `LTSCALE` only. |

`wf1.lsp` used `LTSCALE 30.0`, `PSLTSCALE 1`, `MSLTSCALE 1` for an 8000 × 6000 mm plan (verified). LTSCALE 0 (or tiny) makes any linetype look Continuous; very large values yield one dash per object.

---

## 5. Lineweights

| Command | What it does | Notes |
|---|---|---|
| `LWEIGHT` (`LW`, `LINEWEIGHT`) | Lineweight Settings dialog: default weight, units, display toggle, current weight | Dialog |
| `-LWEIGHT` | CLI one-shot: sets the **current** lineweight for new objects (same as `CELWEIGHT`) | console OK |
| `SETVAR CELWEIGHT` | `0–211` hundredths of mm; `-1` BYLAYER (default), `-2` BYBLOCK | verified |
| `LWDISPLAY` | `OFF` default; `ON` shows lineweights on screen | lineweights always plot |
| `LWDEFAULT` | Default lineweight, `25` = 0.25 mm | |
| `LWUNITS` | `1` mm (default), `0` inches | |

Verified `-LWEIGHT` (one-shot; an extra blank line only repeats the command):

```
Command: -LWEIGHT

Current lineweight: BYLAYER
Enter default lineweight for new objects or [?]: 0.50

Command: -LWEIGHT

Current lineweight: 0.50 mm
Enter default lineweight for new objects or [?]:
```

Accepted values (mm): `0.00 0.05 0.09 0.13 0.15 0.18 0.20 0.25 0.30 0.35 0.40 0.50 0.53 0.60 0.70 0.80 0.90 1.00 1.06 1.20 1.40 1.58 2.00 2.11` (prompt range `0.0mm - 2.11mm`, verified). Multiply by 100 for `CELWEIGHT`/DXF 370 (`0.50 mm` = `50`). `0.00` is the thinnest device-plottable weight. Plotting: CTB styles normally impose weights by colour; STB styles or "Use object lineweight" use the object/layer weight.

---

## 6. Layer tools (Layer ribbon panel)

Each tool acts on the layer(s) of **selected objects** and sets a restore point for `LAYERP`. None of these Express-style tools are exposed in the core console (`getcname` probe, `commands.tsv`); only `-LAYER`/`LAYER`, `VPLAYER` and `-PURGE` (verified) work there. They still run in full-AutoCAD scripts.

| Tool | What it does |
|---|---|
| `LAYMCUR` | Make the selected object's layer current |
| `LAYCUR` | Move selected objects to the current layer |
| `LAYMCH` | Change selected objects' layer to match a picked destination object |
| `LAYOFF` / `LAYON` | Turn off the selected objects' layer(s) / turn all layers on |
| `LAYFRZ` / `LAYTHW` | Freeze the selected objects' layer(s) / thaw all layers |
| `LAYLCK` / `LAYULK` | Lock / unlock the selected object's layer |
| `LAYISO` | Isolate selected objects' layers; hides (Off default) or **Locks and fades** others |
| `LAYUNISO` | Restore layers hidden/locked by `LAYISO` |
| `LAYP` / `LAYERP` | Undo the last layer change or layer-dialog change |
| `LAYMRG` | Merge layers into a target: objects move, source layers are purged |
| `LAYDEL` | Delete all objects on a layer and purge it (refuses 0/current; irreversible) |
| `LAYTRANS` | Layer Translator: map drawing layers to a standards (DWS) file or another drawing |
| `LAYWALK` | Step through layers showing only the current step (Walk/Restore/Quit) |
| `LAYVPI` | Freeze selected layers in all viewports except the current one |
| `COPYTOLAYER` | Copy objects with the properties of a picked destination layer |
| `SETBYLAYER` | Reset selected objects' overrides to BYLAYER |
| `PURGE` / `-PURGE` | Purge unused layers (`-PURGE LA <name>`) |

```
Command: LAYISO
Select objects on the layers to isolate: <pick a wall line>
Enter setting for layers not isolated [Off/Lock and fade] <Off>:
```
```
Command: LAYMCUR
Select object whose layer will become current: <pick A-WALL entity>
```

Prefer `LAYMRG` over `LAYDEL`: merge into a scratch layer, then purge it.

---

## 7. Layer states

A layer state is a named snapshot of every layer's On/Off, Freeze/Thaw, Lock, Plot, Colour, Linetype, Lineweight, Transparency, New-vp-freeze and plot style, stored inside the drawing. Verified CLI path (inside `-LAYER`):

```
Enter an option [...]: stAte
Enter an option [?/Save/Restore/Edit/Name/Delete/Import/EXport]: Sa
Enter new layer state name: S1
States
On                  Yes
Frozen              Yes
Lock                Yes
Plot                Yes
Newvpfreeze         Yes
Color               Yes
lineType            Yes
lineWeight          Yes
Transparency        Yes
plotStyle           Yes
Enter states to change
[On/Frozen/Lock/Plot/Newvpfreeze/Color/lineType/lineWeight/TRansparency/plotStyle]:
Enter an option [?/Save/Restore/Edit/Name/Delete/Import/EXport]:
```

`?` lists states; `R` restores; `E` chooses which properties are captured; `N` renames; `D` deletes; `I` imports / `EX` exports a `.las` file. `LAYERSTATESAVE` saves a state in one step; the `LAYERSTATE` dialog exports/imports `.las` and updates states. Restoring a state leaves layers created after the state was saved untouched. Use states for disciplines/views (`ARCH`, `ELEC`, `FURN`, `PLOT-1F`), not for organising the dialog.

---

## 8. Layer filters

The Layer Properties Manager filter tree is display-only (there is no `LAYERFILTER`/`FILTERS` command in the 2026 catalogue):

- **Filter group** (funnel button): named rules by layer-name wildcards (`A-*`, `*-DIMS`) and/or properties (colour, linetype, lineweight, plot, freeze, lock, transparency, VP freeze, invert flag, used/unused). Groups can be nested, renamed, deleted and exported.
- `LAYERFILTERALERT` (default 2) controls the warning about filter count slowing the dialog. `SHOWLAYERUSAGE` (0) turns on In-Use/Available columns.

---

## 9. Object transparency

Transparency is a per-layer and per-object property, 0–90 % (0 = opaque).

| Mechanism | How | Verified |
|---|---|---|
| Layer | `-LAYER` → `TR` → `50` → layer list, or dialog Transparency column | yes (`Enter transparency value (0-90):`, prompt mentions `transparency 50%`) |
| New objects | `SETVAR CETRANSPARENCY 50` (default `ByLayer`; also `ByBlock`) | `ByLayer` accepted |
| Per object | Properties palette, or `CHPROP` → `TR` → `40` (`Specify transparency value <ByLayer>:`) | yes |
| Image backgrounds | `TRANSPARENCY` command | — |
| Display | `TRANSPARENCYDISPLAY` (default 1) | — |
| Plot | `PLOTTRANSPARENCYOVERRIDE` (default 1; 2 = force, 0 = ignore) | — |

Inside a block, BYBLOCK transparency behaves like colour (inherited from the insert). Hatches carry their own transparency independent of their layer.

---

## 10. Editing object properties

### 10.1 CHPROP (verified in the 2026 core console)

```
Command: CHPROP

Select objects: L
1 found

Select objects:

Enter property to change [Color/LAyer/LType/ltScale/LWeight/Thickness/TRansparency/Material/Annotative]: C

New color [Truecolor/COlorbook] <BYLAYER>: 3

Enter property to change [...]: LA

Enter new layer name <TEST-A>: TEST-A

Enter property to change [...]: LT

Enter new linetype name <ByLayer>: DASHED

Enter property to change [...]: LW

Enter new lineweight <ByLayer>: 0.5

Enter property to change [...]: TR
Specify transparency value <ByLayer>: 40

Enter property to change [...]:
```

`CHPROP` edits only properties, never geometry. `CHANGE` (alias `-CH`, console OK) does the same plus point/stretch edits on lines, text and blocks. `CHPROP` with a multi-object selection applies each change to the whole set.

### 10.2 MATCHPROP (MA, PAINTER) — GUI

```
Command: MATCHPROP
Select source object:
Current active settings: Color Layer Ltype Ltscale Lineweight Thickness PlotStyle Text Dim Hatch Polyline Viewport Table Transparency
Select destination object(s) or [Settings]:
```

`Settings` ticks which categories transfer (default all on). It copies properties, not geometry or layer freeze state, and is unavailable in the core console (`CHPROP`/`entmod` instead).

### 10.3 PROPERTIES, QUICKPROPERTIES, selection by property

- `PROPERTIES` (`CH`, `MO`, `PR`, `PROPS`, `DDMODIFY`) opens the Properties palette for the selection; with nothing selected it shows drawing defaults (current layer/colour/ltype/weight). `PROPERTIESCLOSE` (`PRCLOSE`) closes it. Groups: General (colour, layer, ltype, ltscale, lweight, transparency, thickness) plus Geometry/Text/Pattern/Attributes per object type.
- `SELECTSIMILAR` selects objects sharing type and chosen property filters (Settings); `QSELECT` filters by object type/property/operator/value (entire drawing or current selection).
- `SETBYLAYER` resets overridden properties of selected objects to BYLAYER; which ones depends on `SETBYLAYERMODE` (default 255 = all). Present in 2026 but not exposed in the console.

### 10.4 DRAWORDER (DR)

Controls stacking order of overlapping objects **within the same space**:

```
Command: DRAWORDER
Select objects: <select objects to reorder>

Select objects:
Enter an object ordering option [Above object/Under object/Front/Back] <Back>: A
Select reference object: <pick the object to go above>
```

`F`/`B` move to front/back of the space; `A`/`U` need a reference object. Also on the Draw Order flyout. `DRAWORDERCTL` (default `3`) puts newly created hatches/objects behind their boundary; `CDORDER` sorts by colour. Draw order inside a block is edited in Block Editor.

---

## 11. Gotchas and troubleshooting

| Symptom | Cause / fix |
|---|---|
| `-LAYER` "hangs" in a script | Every option returns to the option prompt — end with an empty line (`""` in `vl-cmdf`). |
| `Cannot freeze layer "X". It is the CURRENT layer.` | Set another layer current first (verified text). |
| `-LAYER LT CENTER` rejected | Linetype not loaded: `-LINETYPE L CENTER` first. |
| Everything looks Continuous | LTSCALE/CELTSCALE too small or layer linetype is Continuous; check, then `REGEN`. |
| Huge dashes in layout viewport | `PSLTSCALE` = 0; set 1. |
| Lineweights invisible on screen | `LWDISPLAY` OFF (default); plotting unaffected. |
| Need a non-plotting layer | Layer Plot = No (verified) or `Defpoints`. |
| Locked layers fade too much/little | `LAYLOCKFADECTL` (50 default; 0 = no fade). |
| Truecolour plots as a mapped colour | CTB table (`PSTYLEMODE=1`) remaps ACI; use STB or no plot style table. |

## 12. Automation notes

- Use hyphen forms in scripts (`-LAYER`, `-LINETYPE`, `-LWEIGHT`); dialog commands are useless headless. Set `FILEDIA 0`, `CMDDIA 0`, `ATTDIA 0` in `accoreconsole`. `VISRETAIN` 0 makes xref layer overrides revert on reload; `PURGE` refuses layers with objects/current/0/Defpoints (`LAYMRG` first).
- `(getcname "-LAYER")` returns `"-LAYER"`; the `console` column in `commands.tsv` is a `getcname` probe and misses some working hyphen commands (`-ATTDEF`, `-PURGE` work in the console — verified).
- `_`-prefixed keywords (`"_M"`, `"_C"`, `"_LW"`) are localization-safe.

See `07-blocks-attributes.md` for BYBLOCK/BYLAYER inside blocks, attributes and the Block Editor.
