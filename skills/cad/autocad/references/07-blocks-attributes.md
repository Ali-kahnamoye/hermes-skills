# 07 — Blocks, Attributes and Dynamic Blocks

Block definitions and references, insertion, WBLOCK, attributes (creation, editing, extraction, sync), nested/anonymous blocks, a complete dynamic-block workflow, block properties, smart blocks (2024–2026) and purging.

"Verified" items were re-checked on AutoCAD 2026 (R25.1) via `accoreconsole.exe` (`probe/wf1.lsp`, `out/wf1.log`); other transcripts are console probes too. Commands marked **GUI** are not exposed in the core console (`commands.tsv` `console` column / `getcname` probe).

---

## 1. Block model

A block is a named definition stored in the drawing's BLOCK table (a BLOCK record plus the entities between `BLOCK` and `ENDBLK`); an INSERT is a reference that displays the definition at a point/scale/rotation. Verified DXF from `out/entity_dxf_dump.txt`:

```
BLOCK table: ((0 . "BLOCK") (2 . "DXFTEST") (70 . 2) (4 . "") (10 0.0 0.0 0.0) (-2 . <Entity ...>))
INSERT:      ((0 . "INSERT") ... (66 . 1) (2 . "DXFTEST") (10 1000.0 900.0 0.0)
              (41 . 1.0) (42 . 1.0) (43 . 1.0) (50 . 0.0) (70 . 0) (71 . 0) (44 . 0.0) (45 . 0.0))
```

| INSERT DXF code | Meaning |
|---|---|
| `2` | Block name |
| `10` | Insertion point |
| `41` / `42` / `43` | X / Y / Z scale factors |
| `50` | Rotation angle (degrees) |
| `66` | 1 = attributes follow (`ATTRIB` entities, terminated by `SEQEND`) |

`wf1.log` (verified): a `CIRCLE` + `ATTDEF` definition inserted twice produced `INSERT → ATTRIB → SEQEND` for each reference; the drawing held 28 entities, `ssget _X` 24 (definition entities are not in model space).

Rules:
- Blocks **on layer 0 with BYLAYER properties** take the layer/colour/linetype/lineweight of each INSERT (how symbol libraries work). Entities on other layers keep their layer; BYBLOCK takes the insert's properties.
- The base point becomes the insertion point; pick a meaningful snap (centre, corner, grip).
- A definition can contain nested blocks, attributes, dynamic parameters and annotative entities.

---

## 2. Creating block definitions: BLOCK / -BLOCK

| Command | What it does | Notes |
|---|---|---|
| `BLOCK` (`B`, `BMAKE`, `BMOD`) | Create Block dialog: name, base point, objects (retain/convert/delete), behaviour (annotative, scale uniformly, allow exploding), units | Console opens dialog; use `-BLOCK` in scripts |
| `-BLOCK` (`-B`) | Command-line definition | Verified |
| `BLOCKSPALETTE` / `BLOCKSPALETTECLOSE` | Blocks palette (2020+) | GUI |
| `BLOCKICON` | Updates DesignCenter preview icons | |
| `BSAVEAS` | Saves a copy of a block definition under a new name | |
| `PURGE` / `-PURGE` | Removes unreferenced definitions | GUI / console (verified) |

Verified `-BLOCK` transcript (selection by `ALL`; `ssget` selection sets work identically — `wf1.lsp` line 77):

```
Command: -BLOCK
Current settings: Object conversion=Delete

Enter block name or [?]: SYM
Specify insertion base point or [Annotative/mOde]: 0,0

Select objects: ALL
2 found

Select objects:
```

- `Object conversion=Delete`: selected objects are erased and replaced by an INSERT at the same place; `mOde` changes conversion (Retain / Convert to block / Delete).
- Existing name → prompt to redefine; this replaces the definition for **all** references (values of surviving attributes are kept; use `ATTSYNC` for new/changed attributes).
- `-BLOCK` → `?` → `*` lists definition counts (verified):

```
Defined blocks.
User     External     Dependent   Unnamed
Blocks   References   Blocks      Blocks
    0         0           0           0
```

- Block names follow layer-name rules (letters, digits, `_ - $`; no `<>/\":;?*|,=`); case-insensitive.

---

## 3. Inserting blocks: INSERT / -INSERT / MINSERT

| Command | What it does | Notes |
|---|---|---|
| `INSERT` (`I`) | Insert dialog (name, location, scale, rotation, units, attributes, repeat) | Dialog |
| `-INSERT` (`-I`) | Command-line insert | Verified; best for scripts |
| `MINSERT` | Inserts a rectangular array of one block (rows × columns, spacing) | console OK; reference is an array, not separate inserts |
| `CLASSICINSERT` (`DDINSERT`) | Pre-2020 Insert dialog | GUI |

Verified `-INSERT` transcript, including units conversion and the attribute prompt:

```
Command: -INSERT
Enter block name or [?]: SYM

Units: Millimeters   Conversion:    1.0000
Specify insertion point or [Basepoint/Scale/X/Y/Z/Rotate/Explode/REpeat]: 3000,3000

Enter X scale factor, specify opposite corner, or [Corner/XYZ] <1>: 1
Enter Y scale factor <use X scale factor>: 1

Specify rotation angle <0>: 0

Enter attribute values
Number: <A1>: B7
```

- Options at the insertion-point prompt: `Basepoint` (re-pick the base point), `Scale` (then a scalar), `X`/`Y`/`Z` (individual factors), `Rotate` (rotation first), `Explode` (insert already exploded — attributes become ATTDEFs, values lost), `REpeat` (place copies until Esc).
- `Units: Millimeters Conversion: 1.0000` comes from the block's `INSUNITS` vs the drawing's: a block drawn in metres (`INSUNITS 6`) inserted into a mm drawing scales automatically. Set `INSUNITS` correctly in libraries.
- Attribute prompts appear only for variable attributes: `ATTREQ 1` (default) prompts, `ATTREQ 0` silently uses defaults; `ATTDIA 1` (default) shows the value dialog in GUI AutoCAD, `ATTDIA 0` forces the command line.
- LISP pattern (verified, `wf1.lsp` line 78): `(vl-cmdf "_.-INSERT" "SYM" "3000,3000" "1" "1" "0" "B7")`; with `ATTREQ 0` the trailing attribute value is omitted.
- Inserting a `.dwg` whose stored block name already exists gives `Duplicate definition of block NAME ignored.` and the existing definition is used (verified). Use the `Blocks palette` or rename before inserting to pull in the new geometry.
- `MINSERT` prompt order: block name, insertion point, scale, rotation, number of rows, number of columns, row spacing, column spacing. A MINSERT cannot be exploded into individual inserts.

---

## 4. BASE

`BASE` sets the drawing's insertion base point (default `0,0,0`) — the point that lands on the insertion point when this drawing is inserted as a block elsewhere (and the reference for `WBLOCK *`). Prompt: `Enter base point <0,0,0>:`. Console OK.

---

## 5. Writing blocks out: WBLOCK / -WBLOCK

| Command | What it does |
|---|---|
| `WBLOCK` (`W`) | Write Block dialog: source (block / entire drawing / objects), base point, objects, file name, insert units |
| `-WBLOCK` (`-W`) | Command-line version (verified) |

**2026 prompt order** (verified — the output file is requested **first**):

```
Command: -WBLOCK
Current settings: Object conversion=Delete
Enter name of output file: C:/ProgramData/hermes/autocad/out/p_sym.dwg

Enter name of existing block or
[= (block=output file)/* (whole drawing)] <define new drawing>: SYM
```

Second variant — new drawing from selected objects (blank at the block-name prompt → base point → selection):

```
Enter name of output file: .../out/p_new.dwg
Enter name of existing block or [=/*] <define new drawing>:      (blank = new drawing)
Specify insertion base point or [mOde]: 0,0
Select objects: ALL
Select objects:
```

Both produced a DWG (25–27 KB) that can be inserted back. `=` stores the file under the same name as the block; `*` writes the whole drawing (with `BASE` as insertion point). `WBLOCKCREATEMODE` (1) is the 2025+ sysvar affecting write-block creation mode. A WBLOCK'ed block keeps its block name inside the file, so re-inserting it into the source drawing reports `Duplicate definition of block SYM ignored.` (verified) — rename or delete the old definition first.

---

## 6. Exploding and borrowing from blocks

| Command | What it does | Notes |
|---|---|---|
| `EXPLODE` (`X`) | Breaks block references, polylines, dimensions, hatches, MINSERT/arrays, 3D solids into components | Verified console OK |
| `XPLODE` | Explode with per-object control: Individually/Globally, colour, layer, linetype, inherit from parent, scale | GUI |
| `BURST` | Explodes a block reference but converts its ATTRIBs to TEXT/MTEXT (values preserved) | Express Tool, GUI |
| `NCOPY` | Copies objects nested inside blocks/xrefs out into the drawing | GUI |

Gotchas: `EXPLODE` of an attributed block returns `ATTDEF` definitions with **default values** — the per-reference values are lost; use `BURST` if the text must remain. `EXPLODE` of a block that is non-uniformly scaled (different X/Y scale) works only when `EXPLMODE 1` (default); `0` refuses. Exploding a dynamic block yields its current-state geometry, not a dynamic block. Attributes on nested blocks remain inside the parent.

---

## 7. Attribute definitions: ATTDEF / -ATTDEF

An attribute definition is a special `ATTDEF` entity inside a block definition. Each INSERT of that block creates one `ATTRIB` per non-constant definition, storing the chosen value plus the text formatting.

```
Command: -ATTDEF
Current attribute modes:
Invisible=N  Constant=N  Verify=N  Preset=N  Lock position=Y  Annotative=N  Multiple line=N
Enter an option to change [Invisible/Constant/Verify/Preset/Lock position/Annotative/Multiple lines] <done>:
Enter attribute tag name: NUM
Enter attribute prompt: Number:
Enter default attribute value: A1
Current text style:  "Standard"  Text height:  2.5000  Justify:  Left
Specify start point of text or [Justify/Style]: 0,130
Specify height <2.5000>: 50
Specify rotation angle of text <0>: 0
```

- **Gotcha:** the first prompt is the modes menu — send an empty line to accept `<done>` before the tag name. `wf1.lsp` does this: `(vl-cmdf "_.-ATTDEF" "" "NUM" "Number:" "A1" "0,130" "50" "0")` (verified).
- Attribute **modes**: `Invisible` (hidden until `ATTDISP`), `Constant` (same value on every reference, no ATTRIB entity created), `Verify` (re-prompt on insert), `Preset` (default value inserted without prompting), `Lock position` (default **Y** in 2026), `Annotative`, `Multiple lines` (MTEXT-style attribute).
- Tag: identifier used by ATTEXT/ATTEDIT (no spaces; unique in the block). Prompt: text shown at insert. Default: value offered.
- `ATTDEF` dialog has tabs Attribute (tag/prompt/default/modes), Text Options (style, justification, height, rotation, annotative, lock position) and Properties (layer, colour, ltype, lweight, transparency, plot style, width factor, oblique, upside-down, backward).
- Text style/height come from the current `TEXTSTYLE`/`TEXTSIZE` (`Standard` 2.5 in the metric template; `wf1` used 50 for an 8000 mm plan).

---

## 8. Editing, syncing and extracting attributes

| Command | What it does | Notes |
|---|---|---|
| `-ATTEDIT` (`-ATE`, `ATTE`) | Command-line attribute edit (global or one-by-one) | Console OK (global path verified) |
| `EATTEDIT` | Enhanced Attribute Editor for a block reference: Attributes / Text Options / Properties tabs; edits value, style, height, layer, colour | GUI, double-click a block |
| `ATTIPEDIT` (`ATI`) | In-place edit of one attribute value on screen | GUI |
| `ATTSYNC` | Updates block references with new/changed attributes from a block definition | GUI |
| `BATTMAN` | Block Attribute Manager: reorder (Move Up/Down), edit, remove, add attributes, Sync all references | GUI |
| `ATTEXT` (`DDATTEXT`) / `-ATTEXT` | Extracts attribute data to a file (deprecated; formats DXF/CDF/SDF, template file) | `-ATTEXT` not in console |
| `ATTOUT` / `ATTIN` | Export/import attribute data as tab-delimited text; `ATTREDEF` redefines a block and updates attributes in one step | GUI |
| `ATTDISP` | `Normal` / `ON` / `OFF` — global attribute visibility | console OK |
| `BCOUNT` | Classic Express Tool block count | **Not in the 2026 catalogue**; `COUNT` is the current count command; console says `Unknown command "BCOUNT"` |
| `ATTMODE` | Sysvar: 0 attributes off, 1 normal, 2 all visible (overrides Invisible) | default 1 |
| `ATTREQ` / `ATTDIA` | Prompt for values (1) / show dialog (1) | defaults 1/1 |

Verified global find-and-replace with `-ATTEDIT` (No to one-at-a-time):

```
Command: -ATTEDIT

Edit attributes one at a time? [Yes/No] <Y>: N

Performing global editing of attribute values.
Edit only attributes visible on screen? [Yes/No] <Y>: N

Drawing must be regenerated afterwards.
Enter block name specification <*>: SYM

Enter attribute tag specification <*>: NUM

Enter attribute value specification <*>: *

1 attributes selected.
Enter string to change: B7
Enter new string: D9
```

- Global mode replaces substrings across all matching attributes of all references and requires a `REGEN`.
- One-at-a-time mode (`Y`) is the rest of the classic options — it first asks `Select Attributes:` (needs a pick, so unusable headless) and then prompts per attribute `Enter an option [Value/Position/Height/Angle/Style/Layer/Color/Next] <N>:`; `V` = new value, `P` position, `H` height, `A` angle, `S` style, `L` layer, `C` colour, `N` next. Edit a single reference's attributes with `EATTEDIT`, `ATTIPEDIT` or the Properties palette (Attributes section) instead.
- After changing a block's ATTDEFs (add/remove/rename/reorder), `ATTSYNC` (or `BATTMAN` → Sync) updates every reference: surviving tags keep their values, new tags get defaults. Close the Block Editor before syncing.
- Values live in the `ATTRIB` entities; ATTDEF order in the definition sets tab/column order for `ATTEXT`/`ATTOUT`.
- `-ATTEXT` (deprecated) extracts attributes to DXF/CDF/SDF files; CDF/SDF need a template with `BL:NAME`, `BL:X`, `BL:Y`, `BL:LEVEL`, `BL:NUMBER` plus tag names. `ATTOUT`/`ATTIN` are the modern tab-delimited equivalents.

---

## 9. Block Editor and dynamic blocks

Block Editor commands (all GUI; none exposed in the core console):

| Command | Alias | What it does |
|---|---|---|
| `BEDIT` | `BE` | Opens the block definition in the Block Editor (or create a new block) |
| `BCLOSE` | `BC` | Exit the Block Editor; asks to save/discard changes |
| `BSAVE` | `BS` | Save the block definition and keep editing |
| `BTESTBLOCK` | | Opens a test window to try parameters/grips before closing (older docs call it `TESTBLOCK`; the 2026 command is `BTESTBLOCK`) |
| `BPARAMETER` | `PARAM` | Add a dynamic parameter |
| `BACTION` | `AC` | Add an action attached to a parameter |
| `BACTIONBAR` | | Show/hide action bars for selected parameters (also `PARAMETERS`/`PAR` opens the Parameters Manager; `BESETTINGS` sets editor options) |
| `BTABLE` | | Block Properties table and its grip (with a Lookup parameter) |
| `BVSTATE` | `BVS` | Create, set, rename or delete visibility states |
| `BVHIDE` / `BVSHOW` | | Make selected objects invisible/visible in the current or all visibility states |

**Not in the 2026 command catalogue:** `BLOOKUPTABLE`, `BGRIPSET`, `BAUTHORPALETTE` (older documentation names). Lookup tables are created through the Lookup parameter's table (or `BTABLE`), grip appearance through the parameter's grip settings, and authoring palettes are shown/hidden via `BESETTINGS` / the ribbon's Block Editor panels.

### 9.1 Parameters (`BPARAMETER`) — all types

| Parameter | What it defines | Typical actions |
|---|---|---|
| Point | A grip that moves a point when the block is dragged (base grip) | Move |
| Linear | A distance between two points along an axis (horizontal/vertical/any angle) | Move, Stretch, Scale, Array |
| Polar | Distance + angle from a base point | Move, Polar Stretch, Scale, Array |
| XY | Independent X and Y distances from a base point | Move, Stretch |
| Rotation | An angular parameter around a base point | Rotate |
| Flip | A reflection axis (mirror line) with a flip grip | Flip |
| Alignment | Aligns the block with the UCS/another object when inserted/rotated | (no action; sets alignment) |
| Visibility | Defines multiple visibility states selectable from a grip/dropdown | Visibility states (BVSTATE, BVHIDE/BVSHOW) |
| Lookup | A user-defined list of input values mapped to outputs | Lookup (with BTABLE / lookup table) |
| Base | Alternative base point for a dynamic block (multiple insertion points) | (grip only) |

These are the types offered by `BPARAMETER` (Alignment, Base, Flip, Linear, Lookup, Point, Polar, Rotation, Visibility, XY). Each parameter gets a grip and label; its Properties page controls grip visibility/number, distance type (Increment/List), value set and editability.

### 9.2 Actions (`BACTION`)

| Action | Works with | Effect |
|---|---|---|
| Move | Point, Linear, Polar, XY | Moves selection with the grip |
| Scale | Linear, Polar, XY | Scales selection relative to a base |
| Stretch | Linear, Polar, XY | Stretches selection; the stretch frame defines what moves and what stays |
| Polar Stretch | Polar | Stretch around a base point, rotates the frame with the object |
| Rotate | Rotation | Rotates selection |
| Flip | Flip | Mirrors selection about the flip axis |
| Array | Linear, Polar, XY | Repeats selection in an array |
| Lookup | Lookup | Sets properties/visibility state from lookup-table input |
| Chain | any | Runs several actions from one parameter |

The action bar (toggled by `BACTIONBAR`) lists actions attached to a parameter; double-click an action to edit its selection set. `BCONSTRUCTION` geometry is never plotted and disappears outside the editor — use it for frames/guides.

### 9.3 Visibility states and lookup tables

- A **Visibility** parameter holds named states (`OPEN`, `CLOSED`, …). `BVSTATE` creates/sets/deletes them; `BVHIDE`/`BVSHOW` assign selected objects to the current state; the grip or Properties → Visibility switches states at insert time.
- A **Lookup** parameter + table maps an input (`Size` = `DN50`, `DN80`…) to visibility states, parameter values or properties. `BTABLE` (Block Properties table) shows table columns in a grip popup; enable "Allow selecting when inserting" to offer the choice at `INSERT`.

### 9.4 Worked example — stretchable, flippable, two-state bracket `TAG-DYN`

1. On layer 0 (BYLAYER) draw base rectangle `0,0`–`20,10` and tail `20,0`–`40,10`.
2. `BEDIT` → name `TAG-DYN`, base point `0,0`.
3. `BPARAMETER` Linear from `20,10` to `40,10`; Properties → Value set *Increment* 5, min 20, max 60; name `Length`. `BACTION` Stretch → pick parameter → frame around `40,10` → crossing window over the tail's right corners → Enter. Dragging the grip now stretches the tail.
4. `BPARAMETER` Flip, axis `0,-5`–`0,15`, name `FlipTail`; `BACTION` Flip → parameter → select both rectangles. `BPARAMETER` Visibility, name `Variant`; `BVSTATE` New `STD`, New `LONG`; in `STD` `BVSHOW` the short tail, in `LONG` `BVHIDE` it and show an extension line.
5. Drag grips or `BTESTBLOCK` to test; `BSAVE`, then `BCLOSE`.
6. `-INSERT TAG-DYN 0,0 1 1 0`; Properties shows Dynamic-input fields `Length`, `FlipTail`, `Variant` (STD/LONG); the reference grips do the same. `RESETBLOCK` restores default state.

Use ASCII names without spaces for parameters and lookup values; one parameter can drive several actions with `Chain`.

---

## 10. Anonymous and nested blocks; block properties

### 10.1 Anonymous blocks

AutoCAD creates system blocks whose names start with `*`:

| Prefix | Origin |
|---|---|
| `*D` | Dimension geometry (verified: DXFTEST dump contains BLOCK records `*D1`, `*D2`, referenced as `(2 . "*D1")` by the DIMENSION entities) |
| `*U` | Unnamed blocks generated by AutoCAD (hatches, associative objects, wipeouts) |
| `*T` / `*X` / `*E` | Anonymous geometry for other compound objects |

They cannot be inserted by name and regenerate from their owner; never edit them. `-BLOCK ? *` lists them under "Unnamed Blocks".

### 10.2 Nested blocks and in-place editing

- A block definition may contain INSERTs of other blocks; insertion transforms compose (scale/rotation of the parent apply to nested geometry). Explode repeatedly to reach leaf entities, or use `NCOPY` to copy nested geometry without exploding.
- Xrefs attached into a block definition are nested xrefs and must be present for the block to display them.
- `REFEDIT` (Edit Block In-place) edits a selected reference's definition in place with the rest of the drawing faded; `REFSET` adds host objects to the working set; `REFCLOSE` saves or discards. `XOPEN` opens the definition (block or xref) in a separate window. All GUI (`console` blank).

### 10.3 Block properties (creation / Properties palette)

| Property | Effect |
|---|---|
| Block unit | The block's `INSUNITS`; drives the automatic scale on insert (verified `Units: Millimeters Conversion: 1.0000` line) |
| Scale uniformly | On: insertion forces X=Y=Z (one scale field); Off: allows non-uniform scales (X/Y/Z). Non-uniformly scaled inserts cannot be exploded unless `EXPLMODE 1`, and dynamic parameters/actions may behave unpredictably |
| Allow exploding | Off: `EXPLODE` rejects the reference ("1 was not exploded") |
| Annotative | On: the block carries its own annotation scales; each reference can have several scales (`OBJECTSCALE`, `AIOBJECTSCALEADD`, `CANNOSCALE`, `SCALELISTEDIT`, `ANNOALLVISIBLE`). Off: one fixed size |
| Layer / Colour / Linetype / Lineweight / Transparency | On a reference these override BYLAYER/BYBLOCK values inside the block; usually leave BYLAYER |

---

## 11. Smart blocks and conversion tools (2024–2026)

| Command | Since | What it does |
|---|---|---|
| `BCONVERT` / `-BCONVERT` | 2025+ | Converts selected objects into a block definition (and places a reference) |
| `BDETECT` (`DETECT`) | 2026+ | "Detect and Convert": identifies objects in the drawing that look like repeated blocks and proposes converting them |
| `BSEARCH` / `-BSEARCH` (`BCONVERT` alias) | 2026+ | Finds matching instances of an object/block geometry to convert or reuse as blocks |
| `PLACEBLOCK` | 2024+ | Places a Smart Block detected from drawing context |
| `BREPLACE` / `-BREPLACE` | 2024+ | Replaces an existing block with a specified block |

Related sysvars: `BLOCKCREATEMODE 0`, `BLOCKREDEFINEMODE 1`, `WBLOCKCREATEMODE 1`, `BLOCKSDATACOLLECTION ON`, `BSEARCHINCLUDEEXISTINGBLOCKS 3`, `BLOCKSYNCFOLDER` (empty), `BLOCKTARGETCOLOR 3`, `BLOCKEXCLUDECOLOR 7`, `BLOCKINCLUDECOLOR 3` (highlight colours). These commands are GUI-only (`getcname`). Workflow: `BDETECT` reviews repetitions, `-BCONVERT`/`BSEARCH` convert, `-BREPLACE` (classic `BLOCKREPLACE`) swaps library blocks.

---

## 12. Purging unused blocks

Verified `-PURGE` prompt (works in the core console even though `commands.tsv` `console` column is blank for `-PURGE`):

```
Command: -PURGE

Nested items = Off    Orphaned data = Off
Enter type of unused objects to purge [Blocks/DEtailviewstyles/Dimstyles/Groups/LAyers/LTypes/MAterials/MUltileaderstyles/Plotstyles/SHapes/textSTyles/Mlinestyles/SEctionviewstyles/Tablestyles/Visualstyles/Regapps/Zero-length geometry/Empty text objects/Orphaned data/All]: B
Enter name(s) to purge <*>: TMPB
Verify each name to be purged? [Yes/No] <Y>: N
Deleting block "TMPB".
1 block deleted.
```

```
Command: -PURGE
Enter type of unused objects to purge [...]: B
Enter name(s) to purge <*>: TMPB
Verify each name to be purged? [Yes/No] <Y>: N

No unreferenced blocks found.
```

- The second result means the block is still referenced (here by an INSERT); purge removes only definitions with **zero** references. Delete/explode references first, or purge all with `-PURGE B * N`.
- `Nested items = Off` purges only top-level unreferenced items; enable "Purge nested items" (or purge repeatedly) when a block is referenced only by another unused block. `*D`/`*U` blocks purge only when their owner is gone.
- The `PURGE` dialog adds "Purge All" and previews; `-PURGE` is scriptable.

---

## 13. Gotchas and troubleshooting

| Symptom | Cause / fix |
|---|---|
| `-ATTDEF` prompts go out of step | The first prompt is the modes menu (`<done>`); send an empty line first (verified). |
| Attributes vanish after `EXPLODE` | Exploding returns ATTDEF definitions with defaults; use `BURST` (values → text) or edit attributes instead. |
| New attribute not shown on old references | Run `ATTSYNC` (or `BATTMAN` → Sync) after changing the definition. |
| `EXPLODE` refuses a reference / `PURGE` finds nothing | Non-uniform scale with `EXPLMODE 0` or "Allow exploding" off; `PURGE` needs zero references and nested items on. |
| `Duplicate definition of block X ignored.` | Inserted `.dwg` carries the same internal block name (verified); rename/delete existing definition first. |
| `-WBLOCK` prompts out of order vs older docs | 2026 asks for the output file **first**, then the block name / blank for new drawing (verified). |
| `BEDIT`/`ATTSYNC`/`BATTMAN` "Unknown command" in core console | They are GUI-only (commands.tsv `console` blank); use full AutoCAD or `-INSERT`/`-BLOCK`/`-ATTDEF`/`-ATTEDIT`/`-PURGE`. |
| Insert scales the block wrongly / attribute invisible | Wrong `INSUNITS` at definition; `ATTDISP OFF`, Invisible mode or `ATTMODE 0`. |
| `BCOUNT` "Unknown command" | Not a 2026 command; use `COUNT` or `-BLOCK ? *` counts. |

---

## 14. Minimal end-to-end script (verified, wf1)

```lisp
(vl-cmdf "_.-ATTDEF" "" "NUM" "Number:" "A1" "0,130" "50" "0")   ; leading "" accepts <done>
(vl-cmdf "_.-BLOCK" "SYM" "0,0" ss "")                          ; ss = circle + 2 lines + ATTDEF
(vl-cmdf "_.-INSERT" "SYM" "3000,3000" "1" "1" "0" "B7")        ; ATTREQ 1 → attribute prompt
(vl-cmdf "_.-INSERT" "SYM" "7000,5000" "1" "1" "0" "C2")
```

Result (verified): two INSERT + ATTRIB + SEQEND triples on layer `0`; `-PURGE B TMPB N` removes an unused definition, while a referenced one reports "No unreferenced blocks found."

See `06-layers-properties.md` for BYLAYER/BYBLOCK values, layer inheritance and colour/linetype/lineweight behaviour that blocks rely on.
