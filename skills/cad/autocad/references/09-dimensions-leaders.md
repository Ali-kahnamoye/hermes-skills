# Dimensions and Leaders — AutoCAD 2026 Command Reference

Dimension entities and styles (associativity, annotative, DIMSCALE), every DIM* command and its
prompts, the DIMSTYLE dialog vs `-DIMSTYLE`, the DIM* system variables with their verified ISO-25
defaults, text override and tolerance formats, multileaders (MLEADER, QLEADER, LEADER, TOLERANCE),
and the verified headless (accoreconsole) limitations.

## 1. How a dimension is built

A dimension is one `DIMENSION` entity plus an anonymous block `*Dn` that draws its lines, arrows and
text. The entity stores definition points, style name, measured value and any text override; the
block regenerates from them. Verified `entget` (`out/entity_dxf_dump.txt`), linear dimension, style
ISO-25:

```
(0 . "DIMENSION") (5 . "2EB") (280 . 0) (2 . "*D1")   ; block name
(10 100.0 -20.0 0.0)       ; definition point on the dimension line
(11 50.0 -18.0986 0.0)     ; text midpoint
(70 . 32)                  ; flags: 32 = rotated/linear, 33 = aligned (bit 1)
(1 . "")                   ; text override ("" = measured value)
(71 . 5) (72 . 1)          ; attachment point, line-spacing style
(41 . 1.0) (42 . 100.0)    ; line spacing factor, actual measurement
(3 . "ISO-25")             ; dimension style name
```

An aligned dimension is identical with **70 = 33**. DXF 42 is the *measured* value; DXF 1 is empty
unless you override the text.

| Concept | What it means in practice |
|---|---|
| Associative | `DIMASSOC` 2 (default, verified) makes a dimension track its geometry — move the line/endpoint, the measurement follows. 1 = non-associative dimension object; 0 = exploded into lines and text. `DIMASO` is the obsolete pre-2002 name. |
| "Non-associative dimension created." | Message printed (verified) when the two definition points were typed/picked in empty space instead of snapped to an object. The dim is valid but will not update. |
| DIMSCALE | Global size multiplier for all dimension variables. 1 = true size; 0 = scale by the layout/viewport scale factor. Match the plot scale (1:50 → 50) or use annotative dims. |
| Annotative dims | A style created with `-DIMSTYLE _AN` (or the dialog's Annotative box) scales with `CANNOSCALE` instead of DIMSCALE. `DIMANNO` reads whether a dim is annotative. Use annotative **or** DIMSCALE, never both. |
| DIMTXSTY | Dimension text uses this text style; a fixed height there overrides DIMTXT. |
| Layer | New dimensions go to the current layer unless `DIMLAYER` names one ("use current" default). |

## 2. Command map

Console = core-console availability (2026-12-18 probe).

| Command | Alias | What it does | Console |
|---|---|---|---|
| `DIM` | — | Legacy dimension mode (sub-commands HOR/VER/ALI/RAD…) | yes |
| `DIMLINEAR` | `DLI`, `DIMLIN`, `DIMHORIZONTAL`, `DIMVERTICAL`, `DIMROTATED` | Horizontal, vertical or rotated linear dimension | yes (verified) |
| `DIMALIGNED` | `DAL`, `DIMALI` | Aligned dimension parallel to two points | yes (verified) |
| `DIMANGULAR` | `DAN`, `DIMANG` | Angle between two lines, an arc, or three points | yes |
| `DIMARC` | `DAR` | Arc length (with arc symbol) | yes |
| `DIMORDINATE` | `DOR`, `DIMORD` | X/Y ordinate (datum) dimension | yes |
| `DIMRADIUS` | `DRA`, `DIMRAD` | Radius of a circle/arc | yes, see §9 |
| `DIMDIAMETER` | `DDI`, `DIMDIA` | Diameter of a circle/arc | yes, see §9 |
| `DIMJOGGED` | `DJO`, `JOG` | Jogged (foreshortened) radius | yes |
| `DIMJOGLINE` | `DJL` | Add/remove a jog line on a linear/aligned dim | yes |
| `DIMCONTINUE` | `DCO`, `DIMCONT` | Chain from the previous dimension | yes (verified) |
| `DIMBASELINE` | `DBA`, `DIMBASE` | Stack from a common baseline | yes (verified) |
| `DIMCENTER` | `DCE` | Center mark / centerlines of a circle or arc | yes, see §9 |
| `DIMBREAK` | — | Break dim/extension lines where they cross objects | yes |
| `DIMSPACE` | — | Even spacing between parallel dimensions | yes |
| `DIMEDIT` | `DED`, `DIMED` | Home / New / Rotate / Oblique | yes |
| `DIMTEDIT` | `DIMTED` | Move/rotate text, relocate the dim line | yes |
| `DIMOVERRIDE` | `DOV`, `DIMOVER` | Per-dimension variable overrides | yes (verified) |
| `DIMREASSOCIATE` | `DRE` | Re-attach definition points to geometry | yes |
| `DIMREGEN` | — | Regenerate associative dimensions | yes |
| `DIMDISASSOCIATE` | `DDA` | Strip associativity | yes |
| `DIMINSPECT` | — | Inspection dimensions (numbered balloons) | yes |
| `QDIM` | — | Quick dimension from selected geometry | yes |
| `DIMSTYLE` | `D`, `DDIM`, `DST`, `DIMSTY` | Style Manager dialog | yes but silent no-op (verified) |
| `-DIMSTYLE` | — | Command-line style management | yes (verified) |
| `CENTERMARK` / `CENTERLINE` | `CM` / `CL` | Associative center mark/centerline (2021+) | no |
| `MLEADER` | `MLD` | Multileader (text, block or tolerance content) | yes (verified) |
| `MLEADERSTYLE` | `MLS` | Multileader style dialog | no |
| `MLEADEREDIT` | `MLE` | Add/remove a leader line | yes |
| `MLEADERALIGN` | `MLA` | Align and space multileaders | yes |
| `MLEADERCOLLECT` | `MLC` | Collect block-content multileaders | yes |
| `QLEADER` | `LE` | Legacy quick leader + MTEXT | yes (verified) |
| `LEADER` | `LEAD` | Legacy leader (deprecated) | yes |
| `TOLERANCE` | `TOL` | GD&T feature control frame dialog | yes, creates nothing (verified) |
| `DIMEX` / `DIMIM` | — | Express: export/import dimension styles | no |

## 3. Creating dimensions — verified prompt sequences

### DIMLINEAR

```
Command: DIMLINEAR
Specify first extension line origin or <select object>: 0,0
Specify second extension line origin: 2000,0
Non-associative dimension created.
Specify dimension line location or
[Mtext/Text/Angle/Horizontal/Vertical/Rotated]: _T
Enter dimension text <2000>: <> mm
Specify dimension line location or
[Mtext/Text/Angle/Horizontal/Vertical/Rotated]: 1000,-300
Dimension text = 2000
```

- Enter at the first prompt (`<select object>`) lets you pick a line/arc/circle instead of two points.
  `Horizontal`, `Vertical`, `Rotated` force orientation (Rotated asks for the angle).
- `Text` (`_T`) overrides the text, `Mtext` (`_M`) overrides with MTEXT codes, `Angle` rotates the
  text; both ask for the dimension line location again afterwards.
- `Dimension text = 2000` is AutoCAD echoing the *computed* value (the `<>` was filled in), not the
  raw override.
- Verified variants: `_T "<> mm"` → DXF 1 = `"<> mm"`, DXF 42 = 2000.0; `_M "\A1;<> TYP."` → DXF 1 =
  `"\A1;<> TYP."`; `_T "%%c<>"` → stored literally. `DIMPOST " mm"` instead of an override leaves
  DXF 1 empty and appends the suffix on every dimension of the style.

### DIMCONTINUE

```
Command: DIMCONTINUE
Specify second extension line origin or [Select/Undo] <Select>: 3000,0
Dimension text = 1000
Specify second extension line origin or [Select/Undo] <Select>:
Select continued dimension:
```

Two Enters end it; in scripts `(vl-cmdf "_.DIMCONTINUE" "3000,0" "" "")` (verified in `wf1`).
`Select` picks the dimension to continue from instead of the most recent one.

### DIMBASELINE

```
Command: DIMBASELINE
Specify second extension line origin or [Select/Undo] <Select>: 0,600
Dimension text = 0
Specify second extension line origin or [Select/Undo] <Select>:
Select base dimension:
```

Baseline spacing is `DIMDLI` (ISO-25: 3.75 — raise it for mm drawings).

### DIMOVERRIDE

```
Command: DIMOVERRIDE
Enter dimension variable name to override or [Clear overrides]: DIMTXT
Enter new value for dimension variable <100.0000>: 150
Enter dimension variable name to override:
Select objects:
```

Overrides are stored per dimension (DXF xdata), do not change the style, and are what the DIMSTYLE
dialog's "Override" and the Properties palette show. `Clear overrides` removes them.

### Other DIM* commands — prompt shapes

| Command | Prompts and options |
|---|---|
| `DIMALIGNED` | two ext-line origins (or Enter to select an object), then "Specify dimension line location or [Mtext/Text/Angle]:"; parallel to the points |
| `DIMANGULAR` | "Select arc, circle, line, or <specify vertex>:" → second line/point → "Specify dimension arc line location or [Mtext/Text/Angle/Quadrant]:" |
| `DIMARC` | "Select arc or polyline arc segment:" → location; offers `Partial`, `Leader`, `Text`, `Angle` |
| `DIMORDINATE` | "Select feature:" → "Specify leader endpoint or [Xdatum/Ydatum/Mtext/Text/Angle]:"; leader line only, no arrows |
| `DIMRADIUS` / `DIMDIAMETER` | "Select arc or circle:" → location `[Mtext/Text/Angle]`; radius text gets `R`, diameter gets `Ø` |
| `DIMJOGGED` | "Select arc or circle:" → center/location prompts; jog angle from `DIMJOGANG` (45°) |
| `DIMJOGLINE` | "Select dimension:" → "Specify location on dimension line:" (or pick a jog to remove); linear/aligned only |
| `DIMCENTER` | "Select arc or circle:"; `DIMCEN` > 0 mark size, < 0 centerlines, 0 none |
| `DIMBREAK` | "Select dimension to add/remove break or [Multiple]:" → "Select object to break dimension or [Auto/Manual/Remove] <Auto>:" |
| `DIMSPACE` | "Select dimensions to space:" → "Enter value or [Auto/Base] <Auto>:" (Auto = 2× text height) |
| `DIMEDIT` | "Enter type of dimension editing [Home/New/Rotate/Oblique] <Home>:" → `New`: "Enter new dimension text:"; `Rotate`/`Oblique` ask an angle; then Select objects |
| `DIMTEDIT` | "Specify new location for dimension text or [Left/Right/Center/Home/Angle]:" |
| `DIMREASSOCIATE` | "Select dimension to reassociate:" → "Specify first extension line origin or [Select object] <next>:" |
| `QDIM` | "Select geometry to dimension:" → "Specify dimension line position, or [Continuous/Staggered/Baseline/Ordinate/Radius/Diameter/datumPoint/Edit/seTtings] <Continuous>:" |
| `DIMINSPECT` | "Select dimension:" → "Enter inspection option [Create/Edit/Remove] <Create>:" (balloon: number, date, rate) |
| `DIMREGEN` / `DIMDISASSOCIATE` | no prompt (regen) / Select objects; removes DIMASSOC links |
| `DIM` | legacy "Enter dimension type…" sub-command prompt; old scripts only |

## 4. DIMSTYLE dialog vs -DIMSTYLE

**Dialog `DIMSTYLE`** (`DDIM`, `D`, `DST`): Dimension Style Manager — styles list, Set Current, New,
Modify, Override, Compare; tabs **Lines, Symbols and Arrows, Text, Fit, Primary Units, Alternate
Units, Tolerances**. In the core console it returns silently (verified).

**`-DIMSTYLE`** — verified prompts and option list:

```
Command: -DIMSTYLE
Current dimension style: ISO-25   Annotative: No
Enter a dimension style option
[ANnotative/Save/Restore/STatus/Variables/Apply/?] <Restore>: _S
Enter name for new dimension style or [?]: ARCH-MM
```

| Option | Meaning | Prompt seen |
|---|---|---|
| `Save` | Save the **current DIM* variable values** as a new style (becomes current) | "Enter name for new dimension style or [?]:" |
| `Restore` (default) | Make an existing style current | style name |
| `STatus` | Report variables of the current style | — |
| `Variables` | List every DIM* variable and value for a style | "Enter a dimension style name, [?] or <select dimension>:" then a ~70-line table |
| `Apply` | Apply the current style and overrides to selected dimensions | "Select objects:" (verified) |
| `ANnotative` | Make the current style annotative | "Create annotative dimension style [Yes/No] <Yes>:" (verified) |
| `?` | List styles in the drawing | — |

### Scripted style workflow (verified end-to-end in `wf1`)

`-DIMSTYLE Save` cannot set variables one by one: set the DIM* **system variables**, then save them
into a named style, which also makes it current.

```lisp
(setvar "DIMSCALE" 1.0) (setvar "DIMTXT" 200.0) (setvar "DIMASZ" 180.0)
(setvar "DIMEXO" 100.0) (setvar "DIMEXE" 150.0) (setvar "DIMDEC" 0) (setvar "DIMGAP" 80.0)
(setvar "DIMTAD" 1) (setvar "DIMTIH" 0) (setvar "DIMTOH" 0)
(setvar "DIMCLRD" 256) (setvar "DIMCLRE" 256) (setvar "DIMCLRT" 256)
(vl-cmdf "_.-DIMSTYLE" "_S" "ARCH-MM")          ; creates ARCH-MM from current settings
(vl-cmdf "_.DIMLINEAR" "0,0" "8000,0" "4000,-1000")
(vl-cmdf "_.DIMCONTINUE" "10000,0" "" "")
(vl-cmdf "_.DIMALIGNED" "6000,1000" "6900,1900" "7200,800")
```

`(tblsearch "DIMSTYLE" "ARCH-MM")` confirmed the style. To edit an existing style: `-DIMSTYLE _R
name`, set the variables, `-DIMSTYLE _S name` (answer the rename prompt if the name exists). To
restyle existing dimensions: `-DIMSTYLE _A` + selection (verified "Select objects:") or the dialog's
Update. `DIMEX`/`DIMIM` (Express) move styles between drawings.

Variables are **per style** and copied into each new dimension; a dimension remembers only its
style name plus its own overrides. Changing a style's DIMTXT updates all dims using it on regen;
a `DIMOVERRIDE` sticks.

## 5. DIM* system variables (verified ISO-25 defaults)

Exact `-DIMSTYLE _V ISO-25` output from acadiso.dwt (value + Autodesk description), regrouped. Change
one with `SETVAR name value` or by typing `DIMTXT 200` at the command line.

### Geometry, lines and arrows

| Variable | Meaning | ISO-25 |
|---|---|---|
| `DIMSCALE` | Overall scale factor for all dimension variables; 0 = scale by viewport/layout | 1.0000 |
| `DIMASZ` | Arrowhead size | 2.5000 |
| `DIMTSZ` | Size of oblique tick marks instead of arrows; 0 = arrows | 0.0000 |
| `DIMDLE` | Dimension line extension beyond oblique ticks | 0.0000 |
| `DIMEXO` | Extension line offset from the measured point | 0.6250 |
| `DIMEXE` | Extension line extension beyond the dimension line | 1.2500 |
| `DIMDLI` | Spacing between baseline dimension lines | 3.7500 |
| `DIMBLK` | Arrowhead block name | `ClosedFilled` |
| `DIMBLK1` / `DIMBLK2` | First / second arrow block when `DIMSAH` is on | `ClosedFilled` |
| `DIMSAH` | Different arrow blocks at the two ends | Off |
| `DIMLDRBLK` | Leader arrowhead block | `ClosedFilled` |
| `DIMCLRD` | Color of dimension lines, arrows, leaders (BYBLOCK/BYLAYER/ACI) | BYBLOCK |
| `DIMCLRE` | Extension line color | BYBLOCK |
| `DIMCLRT` | Dimension text color | BYBLOCK |
| `DIMLWD` | Lineweight, dimension lines and leaders (−1 BYLAYER, −2 BYBLOCK, −3 DEFAULT) | −2 |
| `DIMLWE` | Extension line lineweight | −2 |
| `DIMLTYPE` | Linetype of the dimension line | BYBLOCK |
| `DIMLTEX1` / `DIMLTEX2` | Linetype of extension line 1 / 2 | BYBLOCK |
| `DIMFXL` / `DIMFXLON` | Fixed extension line length / enable it | 1.0000 / Off |
| `DIMCEN` | Center mark/centerline size: >0 mark, <0 centerlines, 0 none | 2.5000 |
| `DIMJOGANG` | Jog angle for jogged radius dimensions | 45 |
| `DIMSE1` / `DIMSE2` | Suppress extension line 1 / 2 | Off |
| `DIMSD1` / `DIMSD2` | Suppress dimension line 1 / 2 | Off |
| `DIMSOXD` | Suppress dimension lines outside the extension lines | Off |
| `DIMTOFL` | Force the dimension line between extension lines when text is outside | On |
| `DIMTIX` | Force text between the extension lines | Off |
| `DIMATFIT` | Tight-space placement: 0 both inside, 1 arrows first, 2 text first, 3 either | 3 |
| `DIMTMOVE` | Text move rule: 0 move dim line, 1 add leader, 2 move text freely | 0 |
| `DIMUPT` | User-positioned text: 0 cursor moves dim line, 1 cursor moves text | Off |

### Text placement

| Variable | Meaning | ISO-25 |
|---|---|---|
| `DIMTXT` | Dimension text height | 2.5000 |
| `DIMTXSTY` | Text style for dimension text | `Standard` |
| `DIMGAP` | Gap between text and dimension line | 0.6250 |
| `DIMTAD` | Vertical position: 0 centered, 1 above line, 2 far side, 3 JIS, 4 below | 1 |
| `DIMJUST` | Horizontal position: 0 centered, 1 beside 1st ext line, 2 beside 2nd, 3 above 1st, 4 above 2nd | 0 |
| `DIMTIH` | Text inside ext lines: Off/0 aligned with dim line, On/1 horizontal | Off |
| `DIMTOH` | Text outside ext lines: Off/0 aligned, On/1 horizontal | Off |
| `DIMTVP` | Vertical text offset factor (when DIMTAD is off) | 0.0000 |
| `DIMTFILL` | Text background: 0 none, 1 drawing background, 2 `DIMTFILLCLR` | 0 |
| `DIMTFILLCLR` | Text background color | BYBLOCK |
| `DIMTXTDIRECTION` | Text direction: Off = left-to-right, On = right-to-left | Off |

### Units, rounding, prefixes

| Variable | Meaning | ISO-25 |
|---|---|---|
| `DIMLUNIT` | Linear format: 1 scientific, 2 decimal, 3 engineering, 4 architectural, 5 fractional, 6 Windows desktop | 2 |
| `DIMDEC` | Decimal places, primary value | 2 |
| `DIMDSEP` | Decimal separator — **`,`** in ISO-25 (set `.` for dot notation) | `,` |
| `DIMZIN` | Zero suppression: 0–3 feet/inches, 4 leading, 8 trailing, 12 both | 8 |
| `DIMLFAC` | Scale factor on measured values (e.g. 0.001 for mm→m) | 1.0000 |
| `DIMRND` | Rounding value for all dimension distances | 0.0000 |
| `DIMFRAC` | Fraction format when DIMLUNIT is 4/5: 0 horizontal, 1 diagonal, 2 not stacked | 0 |
| `DIMMZF` / `DIMMZS` | Metric sub-zero factor / suffix | 100.0000 / — |
| `DIMPOST` | Prefix/suffix for the primary value, e.g. `" mm"` (keeps DXF 1 empty) | — |
| `DIMAUNIT` | Angular units: 0 decimal degrees, 1 DMS, 2 grads, 3 radians, 4 surveyor's | 0 |
| `DIMADEC` | Decimal places for angular values | 0 |
| `DIMAZIN` | Angular zero suppression | 0 |
| `DIMARCSYM` | Arc length symbol: 0 none, 1 before text, 2 above text | 0 |
| `DIMALT` | Display alternate units | Off |
| `DIMALTF` | Alternate unit scale factor (0.0394 = mm → inch) | 0.0394 |
| `DIMALTD` | Decimal places, alternate units | 3 |
| `DIMALTRND` | Rounding value, alternate units | 0.0000 |
| `DIMALTU` | Alternate unit format (1–8) | 2 |
| `DIMALTZ` | Alternate zero suppression | 0 |
| `DIMALTTD` | Decimal places, alternate tolerances | 3 |
| `DIMALTTZ` | Zero suppression, alternate tolerances | 0 |
| `DIMAPOST` | Prefix/suffix for alternate values | — |
| `DIMALTMZF` / `DIMALTMZS` | Alternate metric sub-zero factor / suffix | 100.0000 / — |

### Tolerances

| Variable | Meaning | ISO-25 |
|---|---|---|
| `DIMTOL` | Append plus/minus tolerances | Off |
| `DIMTP` / `DIMTM` | Plus (upper) / minus (lower) tolerance | 0.0000 |
| `DIMTDEC` | Decimal places in tolerance values | 2 |
| `DIMTFAC` | Tolerance text height as a factor of DIMTXT | 1.0000 |
| `DIMTZIN` | Zero suppression in tolerance values | 8 |
| `DIMTOLJ` | Tolerance vertical justification: 0 bottom, 1 middle, 2 top | 0 |
| `DIMLIM` | Generate limit dimensions (max/min) instead of tolerances | Off |

### Global / non-style variables

| Variable | Meaning | Default |
|---|---|---|
| `DIMASSOC` | Associativity: 0 exploded, 1 non-associative object, 2 associative | 2 (verified) |
| `DIMLAYER` | Layer for new dimensions; `"use current"` or a layer name | `"use current"` |
| `DIMSTYLE` | Current dimension style name (settable via SETVAR) | `"ISO-25"` |
| `DIMANNO` | Read-only: 1 if the current dimstyle is annotative | 0 |

The variables hold the *current style's* settings, not drawing-wide state: after creating `ARCH-MM`
they read ARCH-MM's values, and `-DIMSTYLE _R ISO-25` reloads ISO-25. Remember ISO-25 prints `2,50`
(`DIMDSEP ,`, `DIMDEC 2`); the common architectural set-up (`DIMDEC 0`, `DIMDSEP .`, `DIMZIN 8`) is
what `wf1` used. `DIMTIH`/`DIMTOH` On means **horizontal**, not aligned — leave them Off.

## 6. Text overrides and tolerance formats

### The `<>` placeholder

| Typed at "Enter dimension text" (`_T`) | Result |
|---|---|
| `<>` | the measured value |
| `<> mm` | value followed by ` mm` (verified: DXF 1 = `"<> mm"`) |
| `L = <>` | prefix before the value |
| `%%c<>` | Ø from the %% code (verified stored literally `"%%c<>"`) |
| `R<>` | radius-style leader text |
| ` ` (one space) | suppresses the text entirely (the line stays) |
| `TYP.` | replaces the value with literal text (no `<>`); still a real dimension |

`<>` is replaced once by the measurement formatted per the style. `DIMPOST` applies when the text
is not overridden; `_T`/`_M` are one-offs. `_M` (Mtext override) unlocks the MTEXT language:
`\A1;<> TYP.` (`\A1;` centres the line), `<> \P second line`, `{\H0.7x;<>}`, `\S+0.05^-0.02;`. The
override lives in DXF 1 (empty = measured value); Properties shows it as "Text override".

### Tolerance formats

| Mode | Set | Appearance |
|---|---|---|
| Basic (default) | `DIMTOL` Off, `DIMLIM` Off | Plain value |
| Symmetric ± | `DIMTOL` On, `DIMTP` = `DIMTM` (e.g. 0.05) | `25.00 ±0.05` |
| Plus/minus deviation | `DIMTOL` On, `DIMTP` 0.05, `DIMTM` 0.02 | `25.00 +0.05/−0.02`, stacked right, decimals aligned |
| Limits | `DIMLIM` On, `DIMTP` 0.05, `DIMTM` 0.02 | two lines: max on top, min below, basic value hidden |
| Custom stack | `_M` with `\S+0.05^-0.02;` | any stack, independent of DIMTOL |

Details: `DIMTDEC` = tolerance decimals (2), `DIMTZIN` = zero suppression (8 = trim trailing zeros),
`DIMTOLJ` = vertical justification (0 bottom, 1 middle, 2 top), `DIMTFAC` shrinks tolerance text
relative to the value, equal `DIMTP`/`DIMTM` prints `±`, alternate-unit tolerances use `DIMALTTD`/
`DIMALTTZ`. If `DIMTOL` and `DIMLIM` are both On, limits win — turn one off. Angular tolerances use
the same variables in degrees per `DIMAUNIT`.

## 7. Multileaders and leaders

### MLEADER (verified prompts)

```
Command: MLEADER
Specify leader arrowhead location or [Text/leader Landing first/Content first/Options] <Options>: 100,100
Specify leader landing location: 200,150
Enter text: NOTE ONE
```

After the text MLEADER stays active for another leader — press Enter (empty line) to end it. In
`vl-cmdf`: `(vl-cmdf "_.MLEADER" "100,100" "200,150" "NOTE ONE" "")` created a `MULTILEADER` whose
DXF 304 is `"NOTE ONE"` (verified).

- First prompt options: `Text` = type the annotation before picking points; `Landing first` = land
  first, arrow last; `Content first` = place content (block/tolerance) first; `Options` = leader
  options (straight/elbow, landing length …).
- Content types: **MText** (default, full MTEXT formatting — see `08-text-fields-tables.md`),
  **Block** (e.g. detail call-out), **None** (with a tolerance frame). Content type, arrow, landing,
  text style and height come from the current multileader style, **not** DIMTXT/DIMSCALE.

### MLEADERSTYLE

Dialog-only (`MLS`; not in the core console). Creates/modifies named multileader styles in the
`ACAD_MLEADERSTYLE` dictionary. Tabs: **Leader Format** (arrow and size, line type, color,
lineweight), **Leader Structure** (max landing length, landing distance, annotative/fixed scale),
**Content** (MText/Block/None, text style, text height, attachment, block, frame). Default
`Standard`.

### MLEADEREDIT / MLEADERALIGN / MLEADERCOLLECT

| Command | Prompts | Does |
|---|---|---|
| `MLEADEREDIT` | "Enter an option [Add leader/Remove leader] <Add leader>:" then select multileader / leader lines | Add a second arrow to an existing multileader (one text, many arrows) or remove a leader line |
| `MLEADERALIGN` | "Select multileaders:" → "Enter an option [Distribute/Spacing/Use current spacing] <Use current spacing>:" | Aligns the text/landings and spaces them evenly (`Spacing` = exact gap) |
| `MLEADERCOLLECT` | "Select multileaders:" → "Enter an option [Insert block/Row/Column] …" | Merges block-content multileaders into one leader with a row/column of blocks |

### QLEADER (verified) and LEADER

```
Command: QLEADER
Specify first leader point, or [Settings] <Settings>: 500,500
Specify next point: 600,550
Specify next point: 700,550
Specify text width <0>:
Enter first line of annotation text <Mtext>: QLEAD TEXT
Enter next line of annotation text:
```

`QLEADER` (`LE`) creates a LEADER plus an MTEXT (verified: `vl-cmdf "_.QLEADER" "500,500" "600,550"
"700,550" "" "QLEAD TEXT" ""` produced the MTEXT). Deprecated but functional. `Settings` opens the
Leader Settings dialog; sizes come from DIM* variables (DIMASZ, DIMGAP, DIMLDRBLK, DIMTXSTY, DIMTXT).
Enter at "Specify text width" keeps unlimited width; a number wraps. `LEADER` (`LEAD`) is the oldest
form: "Specify leader start point:" → next points → "Specify next point or [Annotation/Format/Undo]
<Annotation>:" → "Enter first line of annotation text <options>:". Avoid in new work.

### TOLERANCE (feature control frame)

`TOLERANCE` (`TOL`) opens the Geometric Tolerance dialog (position, flatness, perpendicularity, …
symbols; tolerance value; MMC/LMC/regardless; datum references A/B/C) and builds a TOLERANCE entity
(a feature control frame; the GD&T symbols are text glyphs). In the 2026 core console it returns
without a dialog and **creates nothing** (verified: `vl-cmdf` returns T, `entlast` unchanged); no
hyphen variant. Headless alternatives: MLEADER with tolerance content is also dialog-driven, so draw
the frame with lines/MTEXT or insert a prepared block.

## 8. Annotative dimensions vs DIMSCALE

| Situation | Use |
|---|---|
| Model-space drawing plotted at one scale (1:50 on A1) | `DIMSCALE` 50; DIMTXT 2.5, DIMASZ 2.5 (paper mm) → everything scales by 50 |
| Same dims shown at different scales in several viewports | Annotative dimstyle: `-DIMSTYLE _AN` → "Create annotative dimension style [Yes/No] <Yes>:", each dim carries scales; `CANNOSCALE`/viewport scale picks the size |
| Dimensions on a layout (paper space) | DIMSCALE 1 (or 0 to follow the viewport/layout scale) |
| Mixed | Don't — an annotative dim in a DIMSCALE-scaled style ends up double-sized. Check `DIMANNO`. |

Checklist: `CANNOSCALE` must be in the drawing's scale list (`-SCALELISTEDIT` edits it);
`OBJECTSCALE` adds scales (not in console); `ANNOALLVISIBLE` 0 hides non-current representations.
Headless work: use the scaled (DIMSCALE) style — the `wf1` workflow.

## 9. Headless (accoreconsole) limitations — verified

1. **Entity-pick prompts cannot be satisfied.** No pick device exists; typed coordinates fail:

```
Command: DIMCENTER
Select arc or circle: 5000,5000
No Object Found.
Select arc or circle:
```

   `DIMRADIUS`, `DIMDIAMETER` and `DIMCENTER` therefore cannot complete on a circle/arc headlessly.
   Passing the entity name via `vl-cmdf` (`(vl-cmdf "_.DIMCENTER" circEname)`) returns T but creates
   **no** entity and later arguments are re-read as commands (`Unknown command "6200,5300"`) —
   verified for all three. Workarounds: annotate with `MLEADER`/`QLEADER` text (both work headlessly),
   build a DIMENSION with `entmake`, or run in full AutoCAD. `DIMLINEAR`, `DIMALIGNED`,
   `DIMCONTINUE`, `DIMBASELINE`, `DIMOVERRIDE`, `DIMREGEN`, `QDIM`, `MLEADER`, `QLEADER`, `LEADER`
   all work.
2. **Dialog commands do nothing.** `DIMSTYLE` and `TOLERANCE` return silently and create nothing;
   `MLEADERSTYLE`, `CENTERMARK`, `CENTERLINE` are not available in the core console. Use `-DIMSTYLE`
   and DIM* variables.
3. **Typed points give non-associative dimensions** (`Non-associative dimension created.`, verified).
   With `DIMASSOC` 2 the object could be associative but has nothing to bind to; use
   `DIMREASSOCIATE` or full AutoCAD with object snaps. Scripts should accept non-associative dims.
4. `DIMREGEN` exists (`getcname` YES) but only helps associative dims; otherwise `REGEN`.

## 10. Troubleshooting

| Symptom | Cause / fix |
|---|---|
| Text tiny (2.5 mm on an 8 m room) | DIMTXT/DIMASZ are paper values; set `DIMSCALE` to the plot scale or use annotative. `wf1` uses DIMTXT 200, DIMASZ 180, DIMEXO 100 for a 1:1 mm drawing. |
| Text horizontal instead of aligned | `DIMTIH`/`DIMTOH` On (1). Set both 0/Off. |
| Printed `2,50` instead of `2.50` | ISO-25 `DIMDSEP` is `,`; set `DIMDSEP .`, `DIMDEC` as needed. |
| Trailing zeros (`12.5000`) | `DIMZIN` 8 suppresses them (ISO-25 default); 0/1 keeps them. |
| Ticks/dots instead of arrows | `DIMTSZ` > 0 draws oblique ticks; set 0 and pick `DIMBLK` (`ClosedFilled`, `ArchTick`, `Dot`…). |
| New style didn't change existing dims | Dims keep their style name; `-DIMSTYLE _A` + select (or dialog Update). DIMOVERRIDE values persist. |
| `-DIMSTYLE _S NAME` didn't stick | Save stores the current DIM* values — set variables first, then save. Existing name → rename prompt. |
| No radius/diameter/center dims headlessly | §9 — entity picks impossible; use MLEADER text or full AutoCAD. |
| Baseline dims overlap | Raise `DIMDLI` (3.75 is small for mm drawings) or `DIMSPACE` in full AutoCAD. |
