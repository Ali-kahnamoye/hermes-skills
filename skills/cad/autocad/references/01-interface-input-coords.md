# AutoCAD 2026 — interface, input, coordinates, UCS, snaps and selection

How to drive the AutoCAD 2026 window, command line, coordinate entry, UCS, object snaps and tracking, selection and grips, plus the keyboard/mouse reference. Command names and aliases come from `data/commands.tsv`; sysvar defaults are `data/sysvars.tsv` values (probed from the headless `acadiso.dwt`); shortcut, double-click and mouse tables were parsed from the 2026 CUI (`cuix/AcceleratorRoot.cui`, `DoubleClickRoot.cui`, `MouseButtonRoot.cui`) because the `data/*.tsv` extracts are header-only. "(verified in AutoCAD 2026 core console)" = prompt text captured from `accoreconsole.exe` (`out/wf1d.out.txt`, `out/pdraw*.out.txt`, `out/pui.out.txt`).

## 1. Window map

| Area | What it holds | Control |
|---|---|---|
| Application (A) button | New, Open, Save, Save As, Import, Export, Publish, Plot | top-left |
| Quick Access Toolbar | frequently used commands, undo/redo, workspace drop-down | right-click to customize |
| Ribbon | tabs → panels → buttons, drop-downs, dialog launchers | `RIBBON` toggles; `RIBBONSTATE` 1/0 |
| Drawing area | crosshair + pickbox, UCS icon, ViewCube, Navigation Bar | `UCSICON`, `NAVBARDISPLAY`, `NAVVCUBEDISPLAY` |
| Layout tabs | `Model`, `Layout1`, `Layout2` | `TILEMODE` 1 model / 0 paper; `CTAB` |
| Command line | prompt, history, autocomplete | `COMMANDLINE` / `CLI`, `Ctrl+9`; `TEXTSCR` / F2 |
| Status bar | drafting toggles, annotation scale, workspace gear | right-click a toggle → Settings |

Workspaces: `Drafting & Annotation` (default), `3D Modeling`, `3D Basics` — gear icon or `WSCURRENT`.

Ribbon tabs: **Home** (2D panels: Draw, Modify, Annotation, Layers, Properties, Groups, Utilities, Clipboard, View), Insert, Annotate, Parametric, View, Manage, Output, Add-ins, Collaborate, Automation, Geolocation, Layout; 3D workspaces add Visualize, Solid, Surface, Mesh, 3D Tools. **Contextual tabs** appear only while relevant: Hatch Creation/Editor, Text Editor, Block Editor, Array, Table Cell, Section Plane, Image, the underlays and xrefs, Mesh, Point Cloud.

Status-bar toggles: Grid `F7` (`GRIDMODE`), Snap `F9` (`SNAPMODE`), Ortho `F8` (`ORTHOMODE`), Polar tracking `F10` (`AUTOSNAP` bit 8 / `POLARMODE`), Object snap `F3` (`OSMODE`), 3D object snap `F4`, Object snap tracking `F11` (`AUTOSNAP` bit 16), Dynamic input `F12` (`DYNMODE`), plus display aids — Lineweight (`LWDISPLAY`), Selection cycling (`SELECTIONCYCLING`), Annotation visibility / AutoScale (`ANNOALLVISIBLE`, `CANNOSCALE`), Isolate objects, Quick Properties (`QPMODE`) — and the workspace gear.

Right-click any toggle → Settings. `DSETTINGS` (`DS`, `SE`, `DDRMODES`) opens the Drafting Settings dialog (Snap and Grid, Polar Tracking, Object Snap, Dynamic Input tabs); dialog-only, no hyphen variant — set the sysvars directly in scripts.

## 2. Command line

- Idle prompt `Command:`. Running commands show options in square brackets: `Specify other corner point or [Area/Dimensions/Rotation]:`. Type the **capital letters** without brackets or spaces; keywords are case-insensitive.
- `<...>` is the default: Enter or Space accepts it. Space acts as Enter **except** inside text entry (TEXT, MTEXT, attribute values, dimension text), where it is a literal space.
- Enter/Space on an empty `Command:` line repeats the last command. `Esc` cancels; press `Esc` twice to clear grips. `Ctrl+C` is COPYCLIP — use `Esc` to cancel.
- Autocomplete lists matching commands and recent inputs; with a selection active (noun-verb) the chosen command runs on it. `F2` (`Ctrl+F2`, `TEXTSCR`) opens the full text window.

| Form | Example | Meaning |
|---|---|---|
| `_` prefix | `_LINE`, `_C`, `_W` | language-neutral name/keyword — use in every script and macro |
| `.` prefix | `.LINE` | built-in command, bypassing a LISP redefinition |
| `-` prefix | `-HATCH`, `-LAYER`, `-BOUNDARY`, `-ARRAY`, `-GROUP`, `-MTEXT`, `-TEXT`, `-PLOT` | command-line variant of a dialog/ribbon command |
| `'` apostrophe | `'ZOOM`, `'PAN`, `'OSNAP`, `'ID`, `'SETVAR` | run **transparently** inside another command |
| `MULTIPLE` | `MULTIPLE LINE` → `Enter command name to repeat: LINE` | repeat the next command until Esc |
| `U` / `UNDO` / `REDO` | `U`, `UNDO 5`, `UNDO M`, `UNDO B`; `REDO` | undo one step / several / to mark / back; redo after `U`/`UNDO` |
| `^C^C` | menu macros | cancel twice |
| `NON` / `ZNON` / `M2P` / `FROM` | at a point prompt | suppress osnaps for that pick / suppress 3D osnaps / midpoint of two points / offset from a reference point |
| `.X` `.Y` `.Z` `.XY` `.XZ` `.YZ` | at a point prompt | point filters (§6) |

Transparent example: at `Specify first point:` type `'ZOOM`, press through the prompt with `_E`, and AutoCAD replies `Resuming LINE command.` before asking for the point again. Not every command may be called transparently; finish the command if AutoCAD refuses. In scripts write one input per line, `_` before commands and keywords, and set `OSMODE 0`, `DYNMODE 0`, `CMDECHO 0`, `FILEDIA 0` first.

## 3. Dynamic input

With `DYNMODE` on, tooltips follow the cursor: pointer input (X/Y boxes) and dimension input (length/angle boxes). Type a value, `Tab` between boxes, `Enter` to commit. `@` = relative; `#` = absolute (pointer input defaults to relative, `DYNPICOORDS 0`).

| Sysvar | Default | Values |
|---|---|---|
| `DYNMODE` | 0 | 0 off · 1 pointer only · 2 dimensional only · 3 both |
| `DYNPICOORDS` | 0 | pointer input 0 relative · 1 absolute |
| `DYNPIFORMAT` | 0 | 0 polar · 1 Cartesian |
| `DYNPIVIS` | 1 | 0 never · 1 at prompts · 2 always |
| `DYNPROMPT`, `DYNTOOLTIPS`, `DYNINFOTIPS` | 1 | prompts in tooltips / tooltip visibility / info tips |
| `DYNDIGRIP` / `DYNCONSTRAINTMODE` | 31 / 1 | dynamic grips (bit-code) / constraint display |

Set `DYNMODE 0` in scripts: tooltips slow input and can capture keystrokes. The headless `acadiso.dwt` reads 0.

## 4. Coordinate entry

All coordinates are in the **current UCS**. Angles are counter-clockwise from +X by default (`ANGBASE` 0, `ANGDIR` 0) in decimal degrees (`AUNITS` 0); lengths are decimal (`LUNITS` 2) with 4 places (`LUPREC` 4) in acadiso.dwt. A missing Z defaults to `ELEVATION` (0).

| Form | Example | Meaning |
|---|---|---|
| Absolute Cartesian | `100,60` | X=100, Y=60 from the UCS origin |
| Relative Cartesian | `@100,60` | +100 X, +60 Y from the last point |
| Absolute polar | `150<45` | 150 units from the origin at 45° |
| Relative polar | `@150<45` | 150 units at 45° from the last point |
| Direct distance | `150` | 150 units along the current cursor direction |
| Last point | `@` | re-use the last point |
| 3D Cartesian | `100,60,25` / `@0,0,25` | X,Y,Z absolute / relative |
| Force absolute | `#100,60` | absolute when dynamic input assumes relative |
| Reference offset | `FROM` → base point → `@25,0` | offset from a reference point |
| Midpoint | `M2P` → two points | midpoint between two points |

```
Command: LINE
Specify first point: 0,0                 (absolute)
Specify next point or [Undo]: @800,0     (relative → 800,0)
Specify next point or [Undo]: @600<90    (relative polar → 800,600)
Specify next point or [Undo]: 0,600      (absolute → 0,600)
Specify next point or [Undo]: @600<270   (relative polar → back to 0,0)
Specify next point or [Undo]:
```

**Direct distance** takes the direction from the cursor, so `ORTHOMODE 1` (F8) or polar tracking (F10) must give it a direction: move the crosshair in the desired direction, then type the length — `Command: LINE` → `Specify first point: 0,0` → `Specify next point or [Undo]: 500` lands at 500,0 when the crosshair is to the right.

- Typed coordinates are exact, but running osnaps can still pull a typed point; `OSNAPCOORD` (default 2) decides which wins. In scripts set `OSMODE 0` and use `-OSNAP` or one-shot overrides deliberately.
- `COORDS` (default 1) is the status-bar readout: 0 static, 1 continuous, 2 polar; `Ctrl+I` cycles it. `ID` reports the UCS coordinates of a picked point; `LIST` dumps coordinates; `STATUS` prints modes and extents.

## 5. UCS (User Coordinate System)

The UCS is the plane in which 2D drawing happens (`UCSNAME` is `*WORLD*` when aligned with the WCS). Set it per plan/section/detail instead of rotating geometry. Prompt (verified in AutoCAD 2026 core console): `Specify origin of UCS or [Face/NAmed/OBject/Previous/View/World/X/Y/Z/ZAxis] <World>:`.

| Option | Typed | Prompts / effect |
|---|---|---|
| Origin (a point) | `0,0,0` | moves the origin only |
| World | `_W` | back to the WCS |
| 3 point | `_3` | `Specify new origin point <0,0,0>:` → `Specify point on positive portion of X-axis <…>:` → `Specify point on positive-Y portion of the UCS XY plane <…>:` (verified) |
| X / Y / Z | `_X` `_Y` `_Z` | `Specify rotation angle about X axis <90>:` (verified) — rotate about that axis through the origin |
| ZAxis | `_ZA` | origin, then a point on the new +Z axis |
| Object | `_OB` | UCS from a picked object's plane/face |
| Face | `_F` | click a 3D solid face |
| View | `_V` | parallel to the current view plane |
| Previous | `_P` | previous UCS |
| Save / Restore | `_S` / `_R` | `Enter name to save current UCS or [?]:` / `Enter name of UCS to restore or [?]:` (verified) |
| Named | `_NA` | `Enter an option [Restore/Save/Delete/?]:` (verified) |
| Apply | `_A` | apply the UCS to viewports/layouts |

```
Command: _.UCS
Specify origin of UCS or [Face/NAmed/OBject/Previous/View/World/X/Y/Z/ZAxis] <World>: _3
Specify new origin point <0,0,0>: 10,20,0
Specify point on positive portion of X-axis <11.0000,20.0000,0.0000>: 110,20,0
Specify point on positive-Y portion of the UCS XY plane <10.0000,21.0000,0.0000>: 10,120,0
```

**UCSICON** (verified): `Enter an option [ON/OFF/All/Noorigin/ORigin/Selectable/Properties] <ON>:` — `ON`/`OFF` show/hide the icon, `N` keeps it at the corner, `OR` at the UCS origin, `A` all viewports, `S` selectable, `P` properties. Sysvar `UCSICON` = 3 in acadiso.dwt (on, at origin when possible).

| Sysvar | Default | Meaning |
|---|---|---|
| `UCSNAME`, `UCSORG`, `UCSXDIR`, `UCSYDIR` | `*WORLD*`, 0,0,0, 1,0,0, 0,1,0 | current UCS name/origin/axes (read-only) |
| `UCSFOLLOW` | 0 | 1 = every UCS change switches to plan view |
| `UCSORTHO` | 1 | restore matching orthographic UCS with ortho views |
| `UCSDETECT` | 1 | dynamic UCS on faces (also F6 / `Ctrl+D`) |
| `UCSVP` | 1 | 1 = UCS stored per viewport, fixed |
| `WORLDVIEW` | 1 | VPOINT/3DORBIT input relative to WCS |
| `PLAN` | — | `Enter an option [Current ucs/Ucs/World] <Current>:` then `Regenerating model.` (verified `_W`) |

Gotchas: text drawn in a UCS flipped about an axis can look mirrored/backwards — `UCS _W` and `PLAN _W` restore sanity. `UCSMAN` (`UC`, `DDUCS`) is dialog-only; script with `UCS`.

## 6. Point filters

Type a filter at any point prompt; AutoCAD asks for the missing coordinates, e.g. `Command: LINE` → `Specify first point: .XY` → `(need point to supply X and Y) of 400,300` → `(need Z) 0`.

- `.X` only X, then Y and Z from further points; `.Y`, `.Z` likewise. `.XY` takes X,Y from one pick, Z typed or taken from another point; `.XZ` and `.YZ` are vertical-section filters (XZ from one place, Y from another). `XY`, `XZ`, `YZ` are also separate commands in the catalogue.
- Typical use: build a point from one object's XY and another object's Z, or align 3D geometry with `.TY` plus osnaps. Filters are typed on the command line even with dynamic input on; the keyboard wins at a point prompt.

## 7. Object snaps

Running osnaps are a bit-code sum in `OSMODE`. `4133` (the `sysvars.tsv` default) = 4096 EXT + 32 INT + 4 CEN + 1 END. The stock `acadiso.dwt` dump reads `OSMODE = 0` (no running snaps) — check `(getvar "OSMODE")` rather than assuming either.

| Bit | Mode | Command / override | Snaps to |
|---:|---|---|---|
| 1 | Endpoint | `ENDP` (END) | closest endpoint of a line/arc/polyline segment |
| 2 | Midpoint | `MID` | midpoint of an object/segment |
| 4 | Center | `CEN` | center of a circle, arc, ellipse, elliptical arc |
| 8 | Node | `NOD` | a `POINT` object |
| 16 | Quadrant | `QUA` | quadrant points of a circle/arc/ellipse |
| 32 | Intersection | `INT` | intersection of two objects |
| 64 | Insertion | `INS` | insertion point of text, block, attribute, xref |
| 128 | Perpendicular | `PER` | point perpendicular to an object |
| 256 | Tangent | `TAN` | tangent point on arc/circle/ellipse/spline |
| 512 | Nearest | `NEA` | nearest point on an object |
| 1024 | Geometric Center | `GCE` | center of a closed polyline/spline area |
| 2048 | Apparent Intersection | `APPINT` (APP) | apparent 3D intersection of two objects |
| 4096 | Extension | `EXT` | phantom extension of an arc or line |
| 8192 | Parallel | `PAR` | parallel to a specified line |

Always-available overrides: `FROM`, `M2P`, `NON` (no snap for this pick). 3D osnaps (`3DOSNAP`, F4): `ZVER`, `ZMID`, `ZCEN`, `ZNEA`, `ZPER`, `ZKNO`, `PEDG`, `PINT`, `PNEA`, `PNOD`, `PCL`, `ZNON`.

```
Command: -OSNAP
Enter list of object snap modes: END,MID,CEN,INT,PER
```
(verified in AutoCAD 2026 core console)

`-OSNAP` (`-OS`) takes a comma list and sets `OSMODE`; `NONE` or `OSMODE 0` clears it. The dialog form `OSNAP` (`OS`, `DDOSNAP`) is not scriptable. Keyboard overrides typed at a point prompt (`END`, `MID`, `CEN`, …) apply to **one** pick even with running osnaps off — press Space/Enter after the word, then pick.

| Sysvar | Default | Use |
|---|---|---|
| `OSMODE` | 4133 (table) / 0 (template) | running osnap bit-code |
| `APERTURE` | 10 | osnap target box in pixels 1–50; `APERTURE` → `Object snap target height (1-50) <10>:` (verified) |
| `APBOX` | 0 | 1 draws the aperture box |
| `AUTOSNAP` | 63 | bit-code: 1 marker, 2 tooltip, 4 magnet, 8 polar tracking, 16 osnap tracking, 32 tooltips |
| `OSNAPZ` | 0 | 1 forces snapped points to the `ELEVATION` Z |
| `OSNAPCOORD` | 2 | whether keyboard coordinates or running osnaps win |

Gotchas: turn `OSMODE` off before scripted coordinate entry; raise `APERTURE` to 15–20 on dense drawings and lower `PICKBOX` when picks grab the wrong object; in 3D use `OSNAPZ 1` to keep points at the current elevation.

## 8. Drafting aids: ORTHO, POLAR, GRID/SNAP, ISOPLANE, OTRACK

| Aid | Keys | Sysvars (acadiso.dwt) | Behaviour |
|---|---|---|---|
| Ortho | F8, `Ctrl+L` | `ORTHOMODE` 0 | crosshair constrained to horizontal/vertical. Typed coordinates are **not** constrained. Polar tracking wins when both are on |
| Polar tracking | F10 | `POLARANG` 90, `POLARADDANG` empty, `POLARMODE` 0, `AUTOSNAP` bit 8 | cursor snaps to the increment plus additional angles; increments are set in DSETTINGS → Polar Tracking |
| Grid | F7 | `GRIDMODE` 1, `GRIDUNIT` 0.5,0.5, `GRIDSTYLE` 0, `GRIDMAJOR` 5, `GRIDDISPLAY` 3 | display only — never affects input. `GRIDSTYLE` 0 = dots, 1 = lines; every 5th line is major (`GRIDMAJOR`) |
| Snap | F9 | `SNAPMODE` 0, `SNAPUNIT` 0.5,0.5, `SNAPANG` 0, `SNAPBASE` 0,0, `SNAPTYPE` 0, `POLARDIST` 0 | cursor moves in fixed increments. `SNAPTYPE` 1 = polar snap (`POLARDIST`); `SNAPSTYL` 1 = isometric snap |
| Isoplane | F5, `Ctrl+E` | `SNAPISOPAIR` 0 left, 1 top, 2 right; `SNAPSTYL` 1 | switches which isometric plane the crosshair/snap follow |
| Object snap tracking (AutoTrack) | F11 | `AUTOSNAP` bit 16, `TRACKPATH` 0 | hover osnap points to acquire them, then follow the dotted alignment paths; needs running osnaps |

```
Command: ISOPLANE
Current isoplane: Left
Enter isometric plane setting [Left/Top/Right] <Top>: _L
Current isoplane: Left
```
(verified in AutoCAD 2026 core console — the `<>` default shows `Top` even when the current plane is Left)

For isometric drawing: `SNAPSTYL 1`, `SNAPMODE 1`, `ISOPLANE`/F5, `GRIDMODE 1`. Everyday drafting: `GRIDMODE 1` as a visual reference, `SNAPMODE 0`; `ORTHOMODE 1` plus direct distance entry is the fast orthogonal-wall method.

## 9. Selection

**Noun–verb** (default, `PICKFIRST` 1): select objects first (grips appear), then run the command. `PICKFIRST 0` forces verb–noun. Shift+click removes from the set when `PICKADD` is 2; `PICKADD` 0 makes each pick replace the set, 1 adds without Shift.

With no command active, clicking empty space starts a **window** (drag left→right: only objects fully inside), a **crossing** (drag right→left: inside or crossed), or a **lasso** (freehand drag). `PICKAUTO` is a bit-code: 1 window/crossing, 2 polygon, 4 lasso (default 5 = window/crossing + lasso). A lasso drawn left→right/CCW is a crossing lasso; right→left/CW is a window lasso.

### Options at the `Select objects:` prompt

| Entry | Selects |
|---|---|
| pick | object under the pickbox |
| `W` Window | objects completely inside a rectangle |
| `C` Crossing | objects inside or crossing a rectangle |
| `BOX` | forces rectangle semantics (L→R window, R→L crossing) |
| `WP` WPolygon | objects completely inside a polygon (Enter closes it) |
| `CP` CPolygon | objects inside or crossing a polygon |
| `F` Fence | objects crossed by a chain of line segments (Enter ends it) |
| `ALL` | all objects on thawed layers |
| `P` Previous / `L` Last | previous selection set / most recently created object still present |
| `A` / `R` | Add / Remove mode |
| `G` Group | select a group (by name) |
| `AU` Auto / `SI` Single / `M` Multiple | automatic (default) / one object then finish / pick many without highlighting, then Enter |
| `U` Undo / Enter | remove the last object added / end selection |
| `lasso` | freehand window/crossing selection |

### Command-based selection

| Command (alias) | What it does | Notes |
|---|---|---|
| `SELECT` | builds a selection set without running a command; becomes the **Previous** set (`P`) | keyboard only |
| `QSELECT` | Quick Select dialog: object type, property, operator, value; Include/Exclude; Append/Replace | dialog only, no hyphen variant, not scriptable |
| `FILTER` (`FI`) | Object Selection Filters dialog: named filter lists applied to selections | no hyphen variant; classic use at `Select objects:` (`'FILTER`) |
| `SELECTSIMILAR` | selects all objects similar to the picked ones | `SELECTSIMILARMODE` (130) = properties that must match; `SEttings` option edits it |
| `GROUP` (`G`) / `-GROUP` (`-G`) / `UNGROUP` / `GROUPEDIT` | named groups; `-GROUP` is the script form | `PICKSTYLE` bit 1 sets group picking |
| `AI_SELALL` / `AI_DESELECT` | Select All (this is `Ctrl+A`) / deselect all | all objects in model space or current layout except on frozen or locked layers; there is **no** `SELECTALL` command in the 2026 catalogue |
| `SELECTIONCYCLING` | toggles selection cycling | |

| Sysvar | Default | Values / effect |
|---|---|---|
| `PICKBOX` | 3 | selection target height in pixels |
| `APERTURE` | 10 | osnap target box in pixels (1–50) |
| `PICKADD` / `PICKFIRST` / `PICKDRAG` | 2 / 1 / 2 | add+Shift removes / noun-verb / click-drag window |
| `PICKAUTO` | 5 | bit-code: window/crossing 1, polygon 2, lasso 4 |
| `PICKSTYLE` | 1 | 0 none · 1 group · 2 associative hatch · 3 both; `Ctrl+H` toggles the group bit (0↔1, 2↔3) |
| `SELECTIONCYCLING` | 0 | 0 off · 1 cycle overlapping objects (Shift+Space cycles) · 2 cycle with a list dialog |
| `SELECTIONPREVIEW` / `SELECTIONOFFSCREEN` / `SELECTIONAREA` | 3 / 1 / 1 | preview highlight (0–3) / allow off-screen picks / show selection fill |
| `SELECTSIMILARMODE` | 130 | properties that must match for SELECTSIMILAR |

Gotchas: `PICKSTYLE 1` makes any click on a group select the whole group — set `PICKSTYLE 0` (or Ctrl+H) to pick members; objects on **locked** layers can be picked but not edited, on **frozen** layers they cannot be picked; with `SELECTIONCYCLING` on, Shift+Space or a second click cycles overlapping candidates; `SELECTIONPREVIEW 0` helps on huge drawings; `GRIPOBJLIMIT 100` suppresses grips on big selections.

## 10. Grip editing

Select objects with no command running → blue square **grips** at endpoints, midpoints, centers, quadrants, vertices. Hover to make a grip **hot** (red), click it to edit.

- The status line shows the mode and options, e.g. `** STRETCH ** Specify stretch point or [Base point/Copy/Undo/eXit]:`.
- `Space`/`Enter` (or `Ctrl`+click, or right-click → menu) cycles: **Stretch → Move → Rotate → Scale → Mirror**.
- Type `C` to leave a copy, `B` for a base point, `U` to undo, `X` (or Esc) to exit (command `EXIT`).
- Endpoint grips stretch; midpoint and quadrant grips stretch/move; center grips move; polyline vertex grips stretch both segments. With several objects selected, hot grips on different objects move together. Block references show one grip at the insertion point unless `GRIPBLOCK` is 1.

| Sysvar | Default | Effect |
|---|---|---|
| `GRIPS` | 2 (0 = off) | show grips on selected objects |
| `GRIPSIZE` | 5 | grip box size in pixels (1–255) |
| `GRIPCOLOR`, `GRIPHOT`, `GRIPHOVER` | 150, 12, 11 | unselected / hot / hover colours |
| `GRIPOBJLIMIT` | 100 | no grips when more objects are selected |
| `GRIPBLOCK` | 0 | 0 one grip at the insertion point; 1 grips for block geometry |
| `GRIPMULTIFUNCTIONAL` | 3 | hot-grip menu / cycle behaviour |

Grips are the fastest fix for "move this endpoint there": select, click the endpoint grip, click the new place (or type a coordinate / `@dx,dy`). Esc twice clears grips; `GRIPS 0` disables them.

## 11. Keyboard, function keys, double-click and mouse

### Keyboard shortcuts (CUI accelerator table, AutoCAD 2026)

| Shortcut | Action | Underlying command / macro |
|---|---|---|
| `Ctrl+0` | Clean Screen | CLEANSCREENON / CLEANSCREENOFF |
| `Ctrl+1` … `Ctrl+9` | Properties (1), DesignCenter (2), Tool Palettes (3), Sheet Set (4), dbConnect (6), Markup (7), QuickCalc (8), Command line (9) | each toggles its palette |
| `Ctrl+A` | Select All | AI_SELALL |
| `Ctrl+C` / `Ctrl+X` / `Ctrl+V` | Copy / Cut / Paste clip | COPYCLIP / CUTCLIP / PASTECLIP |
| `Ctrl+Shift+C` / `Ctrl+Shift+X` / `Ctrl+Shift+V` | Copy / Cut with base point; Paste as Block | COPYBASE / CUTBASE / PASTEBLOCK |
| `Ctrl+D` | Toggle Dynamic UCS | `^D` |
| `Ctrl+F2` | Text window | TEXTSCR |
| `Ctrl+H` | Toggle group selection | sets PICKSTYLE 0↔1 / 2↔3 |
| `Ctrl+I` | Toggle coordinate display | COORDS |
| `Ctrl+L` | Toggle Ortho | `^O` |
| `Ctrl+N` / `Ctrl+O` / `Ctrl+P` / `Ctrl+Q` | New / Open / Plot / Exit | NEW / OPEN / PLOT / QUIT |
| `Ctrl+S` / `Ctrl+Shift+S` | Save / Save As | QSAVE / SAVEAS |
| `Ctrl+Y` / `Ctrl+Z` | Redo / Undo | MREDO 1 / `_u` |
| `Ctrl+Shift+H` / `Ctrl+Shift+I` | Toggle palettes / toggle Infer Constraints | HIDEPALETTES–SHOWPALETTES / CONSTRAINTINFER |
| `Ctrl+Shift+L` / `Ctrl+Shift+P` | Select Previous / toggle Quick Properties | `_select` `_p` / QPMODE |
| `Shift+F1` … `Shift+F5` | Subobject filter: none / vertex / edge / face / solid history | sets `SubObjSelectionMode` 0–4 |

### Function keys (default assignments)

F1 Help · F2 text window · F3 object snap (`OSMODE`) · F4 3D object snap · F5 isoplane (Left/Top/Right) · F6 dynamic UCS · F7 grid (`GRIDMODE`) · F8 ortho (`ORTHOMODE`) · F9 snap (`SNAPMODE`) · F10 polar tracking · F11 object snap tracking · F12 dynamic input (`DYNMODE`).

### Double-click behaviour (CUI DoubleClickRoot, 52 object types)

| Double-clicked object | Result |
|---|---|
| Most objects — LINE, ARC, CIRCLE, ELLIPSE, HATCH, HELIX, POINT, RAY, XLINE, REGION, SOLID, 3DFACE, 3DSOLID, WIPEOUT, TABLE, LEADER, MULTILEADER, ARRAY, surfaces, proxy objects | Quick Properties (`QUICKPROPERTIES`) |
| LWPOLYLINE, POLYLINE | `PEDIT` |
| SPLINE | `SPLINEDIT` |
| MLINE | `MLEDIT` |
| MTEXT | `MTEDIT` |
| TEXT, ATTDEF, DIMENSION, TOLERANCE | `TEXTEDIT` |
| ATTRIB | `ATTIPEDIT` |
| Attribute block / dynamic attribute block | `EATTEDIT` |
| Block / dynamic block reference | `BEDIT` (Properties if `BLOCKEDITLOCK` > 0) |
| IMAGE, GEOMAPIMAGE, XREF, SECTIONOBJECT | `IMAGEADJUST`, `REFEDIT`, `LIVESECTION` |

### Mouse

Wheel = zoom; middle drag = PAN; double-click the middle button = Zoom Extents; right-click = shortcut menu (at `Command:` it repeats the last command, during a command it shows the options); Shift+right-click = object snap override menu; Shift+click removes from the selection set (`PICKADD` 2); Shift+Space cycles overlapping objects when `SELECTIONCYCLING` is on. CUI button menu (`MouseButtonRoot.cui`): `AUX1` = Grips Menu, Snap Menu, Cancel, Toggle Snap (`^B`), Toggle Ortho (`^O`), Toggle Grid (`^G`), Toggle Coords, Toggle Isoplane (`^E`), Toggle Tablet (`^T`); `AUX2`/`AUX4` = Snap Menu + Transparent Orbit; `AUX3` = Snap Menu + Transparent Swivel.

## 12. Gotchas

- **Scripts**: `(setvar "OSMODE" 0) (setvar "DYNMODE" 0) (setvar "CMDECHO" 0) (setvar "FILEDIA" 0)` first; restore afterwards. `Ctrl+C` does not cancel a command (it copies) — use Esc. `-` variants exist for dialog commands (`-HATCH`, `-LAYER`, `-MTEXT`, `-TEXT`, `-ARRAY`, `-GROUP`, `-BOUNDARY`, `-PLOT`) but not for `QSELECT`, `FILTER`, `UCSMAN`, `DSETTINGS`, `MLSTYLE`, `MLEDIT`.
