# Visual LISP ActiveX (VLA) and DCL Dialogs

How to drive AutoCAD objects through ActiveX (`vla-*`, `vlax-*`, `vlr-*`) and how to build modal dialogs with DCL — with the measured limits of the headless core console on this install.

## 0. What works where (verified on this host)

Everything below was checked in AutoCAD 2026 with `probe/verify18.lsp` and follow-up console probes.

| Call | accoreconsole.exe (2026) | GUI AutoCAD / VLISP editor |
|---|---|---|
| `(vl-load-com)` | returns, loads the `vlax-`/`vla-`/`vlr-` families | same |
| `vlax-*` before `vl-load-com` | `no function definition: VLAX-MAKE-SAFEARRAY` | not defined either |
| `(vlax-get-acad-object)` | **`nil`** | `#<VLA-OBJECT IAcadApplication>` |
| `(vlax-get-object "AutoCAD.Application")` | returns an `IAcadApplication`; `(vla-get-name acad)` → `"AutoCAD"`, `(vla-get-hwnd acad)` → integer | returns the running instance |
| `(vla-get-documents acad)` | returns `IAcadDocuments` with `(vla-get-count docs)` → **0** | all open documents |
| `(vla-get-activedocument acad)` | `; error: Automation Error. Failed to get the Document object` | the active `IAcadDocument` |
| `(vla-item docs 0)` | error (collection empty) | document by index/name |
| `(vlax-ename->vla-object (entlast))` | `; error: bad argument type: VLA-OBJECT nil` | conversion works |
| `vla-addline`, `vla-get-activedocument`, … | defined as `SUBR` after `vl-load-com`, but need a real document object | work |
| `vlax-3d-point`, `vlax-tmatrix`, `vlax-make-safearray`, `vlax-safearray-fill`, `vlax-safearray->list`, `vlax-make-variant`, `vlax-variant-change-type` | **work** — they are pure data helpers | work |
| `vlr-command-reactor`, `vlr-editor-reactor`, `vlr-reactors`, `vlr-lisp-reactor` | defined as `SUBR` | work |
| `load_dialog`, `new_dialog`, `start_dialog`, `action_tile`, … | defined as `SUBR`, but `(load_dialog "…/hello.dcl")` → **-1**, `(new_dialog "hello" -1)` → `nil` | work |
| `vl-file-dialog`, `vla-object-p` | `nil` (not defined) | GUI file dialog |

**Rule of thumb:** in accoreconsole there is no document in the ActiveX sense — use `entmake`/`entmod`/`vl-cmdf` (file 17). All `vla-*` creation/property examples in this file are for full AutoCAD (script, VLISP editor, or LISP loaded in the GUI). The `vlax-*` data helpers and reactor definitions can be exercised in the console, and are marked verified where tested.

## 1. The ActiveX object model

```
Application (vlax-get-acad-object)
 ├─ Documents ─ Document (vla-get-activedocument)
 │               ├─ ModelSpace ─ entities (Line, Circle, Text, MText, Polyline, BlockReference, …)
 │               ├─ PaperSpace ─ layouts' entities
 │               ├─ Blocks    ─ block definitions (BlockTableRecord) ─ entities
 │               ├─ Layers, Linetypes, TextStyles, DimStyles, UCSs, Views, Dictionaries
 │               ├─ Utility   ─ GetEntity, GetPoint, GetDistance, Prompt…
 │               └─ methods: Regen, ZoomExtents, StartUndoMark, EndUndoMark, GetVariable, SetVariable, …
 └─ Preferences, MenuGroups, …
```

Two access styles, same objects:

- **`vla-*` wrappers** — one LISP function per property/method, generated from the type library: `vla-get-radius`, `vla-put-color`, `vla-addcircle`. Fast to type, discoverable with `vlax-dump-object`.
- **generic `vlax-*`** — `vlax-get-property`, `vlax-put-property`, `vlax-invoke`, `vlax-invoke-method`; take the property/method name as a symbol and work with any COM object (including other applications via `vlax-create-object` / `vlax-get-object` / `vlax-import-type-library`).

Start every file with `(vl-load-com)`.

## 2. Connecting to the drawing

```lisp
(vl-load-com)
(setq acad (vlax-get-acad-object)          ; GUI AutoCAD; nil in accoreconsole
      doc  (vla-get-activedocument acad)   ; the drawing
      ms   (vla-get-modelspace doc)        ; model-space block record
      ps   (vla-get-paperspace doc)        ; current paper-space block record
      blks (vla-get-blocks doc)            ; block definitions collection
      lays (vla-get-layers doc))           ; layer table
```

Useful document calls: `(vla-get-name doc)` (drawing name), `(vla-get-fullname doc)` (path), `(vla-getapplication doc)`, `(vla-getvariable doc "CLAYER")` / `(vla-setvariable doc "CLAYER" "0")`, `(vla-regen doc acAllViewports)` (constant 1), `(vla-zoomextents acad)`, `(vla-startundomark doc)` / `(vla-endundomark doc)`.

For an unsaved/new drawing use `(vla-add (vla-get-documents acad))` in the GUI; in a script you normally already have the active document.

## 3. Creating objects: the `vla-add*` family

All `Add*` methods are called on a collection/space object (usually `ms`) and return the new object.

| Method | Arguments | Notes |
|---|---|---|
| `AddLine(StartPoint, EndPoint)` | two 3D points | |
| `AddCircle(Center, Radius)` | point, real | |
| `AddArc(Center, Radius, StartAngle, EndAngle)` | point, real, radians, radians | counter-clockwise |
| `AddPoint(Point)` | point | |
| `AddText(TextString, InsertionPoint, Height)` | string, point, real | single-line TEXT; set `Rotation` (radians), `StyleName` after |
| `AddMText(InsertionPoint, Width, TextString)` | point, real, string | width in drawing units |
| `AddLightWeightPolyline(VerticesList)` | variant: safearray of doubles `(x1 y1 x2 y2 …)` | 2D vertices only; `Closed` property; `SetBulge` for arcs |
| `AddPolyline(PointList)` | variant of 3D points | heavy 2D/3D polyline |
| `AddEllipse(Center, MajorAxis, RadiusRatio)` | point, vector point, real | |
| `AddSpline(PointsList, StartTangent, EndTangent)` | variants | |
| `AddHatch(...)` | many args — awkward | prefer `-HATCH` or `HATCH` |
| `Blocks.Add(InsertionPoint, Name)` | point, string | creates a block *definition* (returns block); add entities to it |
| `InsertBlock(InsertionPoint, Name, Xscale, Yscale, Zscale, Rotation)` | point, string, 3 reals, radians | insert an existing definition |
| `Layers.Add(Name)` | string | then `put-color`, `put-linetype`, … |

```lisp
(defun c:VLA1 (/ acad doc ms line circle txt mt pts pl)
  (vl-load-com)
  (setq acad (vlax-get-acad-object)
        doc  (vla-get-activedocument acad)
        ms   (vla-get-modelspace doc))
  (setq line (vla-addline ms (vlax-3d-point 0 0 0) (vlax-3d-point 100 0 0)))
  (vla-put-color line 1)                                        ; red
  (setq circle (vla-addcircle ms (vlax-3d-point 50 30 0) 20.0))
  (setq txt (vla-addtext ms "PLAN 1:50" (vlax-3d-point 0 60 0) 5.0))
  (setq mt (vla-addmtext ms (vlax-3d-point 0 80 0) 80.0 "NOTE: ALL DIMENSIONS IN mm"))
  ;; lightweight polyline: flat list of doubles x1 y1 x2 y2 ...
  (setq pts (vlax-make-safearray vlax-vbDouble '(0 . 7)))
  (vlax-safearray-fill pts '(0.0 0.0 60.0 0.0 60.0 40.0 0.0 40.0))
  (setq pl (vla-addlightweightpolyline ms pts))
  (vla-put-closed pl :vlax-true)                                ; :vlax-true / :vlax-false
  (vla-zoomextents acad)
  (princ))
```

```lisp
(defun c:VLA2 (/ acad doc ms blks blk)
  (vl-load-com)
  (setq acad (vlax-get-acad-object)
        doc  (vla-get-activedocument acad)
        ms   (vla-get-modelspace doc)
        blks (vla-get-blocks doc))
  (if (not (tblsearch "BLOCK" "VLA-TAG"))
    (progn
      (setq blk (vla-add blks (vlax-3d-point 0 0 0) "VLA-TAG"))   ; base point + name
      (vla-addcircle blk (vlax-3d-point 0 0 0) 1.0)
      (vla-addline blk (vlax-3d-point -1.5 0 0) (vlax-3d-point 1.5 0 0))))
  (vla-insertblock ms (vlax-3d-point 20 20 0) "VLA-TAG" 1.0 1.0 1.0 0.0)
  (vla-insertblock ms (vlax-3d-point 50 20 0) "VLA-TAG" 2.0 2.0 2.0 (/ pi 4))
  (princ))
```

Notes: scalars are plain LISP numbers/strings; points and arrays are variants. `Rotation` and arc angles are radians in ActiveX (`(/ pi 4)` = 45°). `AddText` height is a plain number in drawing units. Add entities to a block **before** inserting it; adding to an existing block updates all its inserts.

## 4. Reading and writing properties

```lisp
(vla-get-radius circle)                 ; 20.0
(vla-put-radius circle 25.0)            ; returns nil
(vlax-get-property circle 'Radius)      ; 25.0
(vlax-put-property circle 'Color 3)     ; generic form
(vla-get-layer txt)                     ; "0"
(vlax-put-property txt 'Layer "A-TEXT")
```

- `vla-get-XXX` / `vla-put-XXX` exist for every property; the LISP name is the ActiveX name in lower case (`ObjectName`, `TextString`, `InsertionPoint`, `Radius`, `Center`, `Layer`, `Color`, `Linetype`, `Lineweight`, `Rotation`, `Height`, `TrueColor`, `Closed`, `Area`, `Length`, `Handle`).
- **Point properties return variants**, e.g. `(vla-get-center circle)` → a variant holding `(x y z)`. Unwrap: `(vlax-safearray->list (vlax-variant-value (vla-get-center circle)))`. Setting: `(vla-put-center circle (vlax-3d-point 10 10 0))`.
- `(vlax-dump-object obj T)` prints every property (with current value) and method of an object to the command window; `T` = also show methods, `nil` = properties only. Use it as the live API reference on any object you hold.
- `(vlax-property-available-p obj 'Color)` / `(vlax-method-applicable-p obj 'Move)` test capability before calling.
- Text specifics: `TextString` (code 1), `Height` (40), `Rotation` (50, radians), `StyleName` (7), `InsertionPoint` (10), `Alignment` + `TextAlignmentPoint`. MTEXT: `TextString`, `Width`, `InsertionPoint`, `AttachmentPoint`.
- Layer specifics: `Color` (1–255, 256 ByLayer), `Linetype`, `Lineweight` (enums `acLnWt050` etc.), `LayerOn`, `Freeze`, `Lock`, `TrueColor`.

## 5. Collections: `vlax-for`, `Item`, `Count`

```lisp
(defun c:VLA3 (/ acad doc ms n circs)
  (vl-load-com)
  (setq acad (vlax-get-acad-object)
        doc  (vla-get-activedocument acad)
        ms   (vla-get-modelspace doc))
  (setq n 0 circs nil)
  (vlax-for o ms
    (setq n (1+ n))
    (if (= (vla-get-objectname o) "AcDbCircle")
      (setq circs (cons o circs))))
  (foreach c circs (vla-put-color c 2))          ; yellow
  (princ (strcat "\nobjects=" (itoa n) " circles=" (itoa (length circs))))
  (princ))
```

- `(vlax-for var collection ...)` iterates every member; do **not** `setq` the loop variable. `(vlax-map-collection coll 'fn)` applies a function to each member.
- `(vla-get-count coll)` and `(vla-item coll "Name")` (layers/blocks by name) or `(vla-item coll index)`.
- Collections are live: deleting items during `vlax-for` is unsafe — collect the objects (or handles) first, then act.
- `(vla-delete obj)` removes an object (entity, layer, block definition). `ObjectName` strings: `AcDbLine`, `AcDbCircle`, `AcDbArc`, `AcDbText`, `AcDbMText`, `AcDbPolyline` (LWPOLYLINE), `AcDbBlockReference`, `AcDbHatch`, `AcDbSpline`, `AcDbEllipse`, `AcDb3dSolid`, `AcDbLayerTableRecord`, `AcDbBlockTableRecord`.
- Selection sets: `(vla-get-activeselectionset doc)` in the GUI; for programmatic filters use `ssget` (file 17) and convert with `vlax-ename->vla-object`.

## 6. Bridging ename ↔ VLA objects and handles

| Call | Result |
|---|---|
| `(vlax-ename->vla-object en)` | VLA object for an entity name (GUI only — fails in accoreconsole, verified) |
| `(vlax-vla-object->ename obj)` | entity name for a VLA object |
| `(vla-get-handle obj)` | handle as hex string, e.g. `"2CC"` |
| `(handent "2CC")` | entity name from handle |
| `(vlax-erased-p obj)` | `T` if the object was deleted |

```lisp
(setq obj (vlax-ename->vla-object (entlast)))
(setq en  (vlax-vla-object->ename obj))
(= (vla-get-handle obj) (cdr (assoc 5 (entget en))))   ; T
```

## 7. Generic invocation: `vlax-invoke` vs `vlax-invoke-method`

| Call | Behaviour |
|---|---|
| `(vla-addcircle ms pt r)` | typed wrapper; arguments/returns as LISP data |
| `(vlax-invoke ms 'AddCircle pt 5.0)` | invoke a method by symbol; returns the result directly; convenient when the method name is computed or you do not want a `vla-` wrapper |
| `(vlax-invoke-method ms 'AddLine p1 p2)` | COM-style invoke: returns a variant for scalar results, takes by-ref outputs as quoted symbols |
| `(vlax-get-property obj 'Layer)` / `(vlax-put-property obj 'Layer "0")` | property access by symbol |
| `(vlax-get obj 'Layer)` | older short alias of `vlax-get-property` |
| `(vlax-invoke doc 'GetVariable "CLAYER")` | e.g. document methods by name |

```lisp
(setq c1 (vlax-invoke ms 'AddCircle (vlax-3d-point 10 10 0) 5.0))
(setq l1 (vlax-invoke-method ms 'AddLine (vlax-3d-point 0 20 0) (vlax-3d-point 10 20 0)))
(vlax-put-property c1 'Layer "A-WALL")
(vlax-get-property c1 'Radius)                 ; 5.0
```

By-reference outputs (bounding box, intersections, etc.) are passed as quoted symbols and filled with variants:

```lisp
(vla-getboundingbox obj 'minpt 'maxpt)
(setq pmin (vlax-safearray->list (vlax-variant-value minpt))
      pmax (vlax-safearray->list (vlax-variant-value maxpt)))
```

## 8. Variants, safearrays, 3D points and transformation matrices

**Variants** wrap any COM value:

| Function | Purpose |
|---|---|
| `(vlax-make-variant [value [type]])` | build a variant; no args → type 0 (vbEmpty, verified) |
| `(vlax-variant-type v)` | type code (3 = vbLong, 5 = vbDouble, 8 = vbString, 8197 = vbArray+vbDouble, verified) |
| `(vlax-variant-value v)` | unwrap to LISP data (safearray for arrays) |
| `(vlax-variant-change-type v type)` | convert, e.g. Long 42 → String `"42"` (verified) |
| Type constants | `vlax-vbInteger` 2, `vlax-vbLong` 3, `vlax-vbDouble` 5, `vlax-vbString` 8, `vlax-vbObject` 9, `vlax-vbBoolean` 11, `vlax-vbArray` 8192 (verified values) |

**3D points** are variants of a 3-double array: `(vlax-3d-point x y z)` or `(vlax-3d-point '(x y z))`; `(vlax-safearray->list (vlax-variant-value p))` → `(1.0 2.0 3.0)`; type 8197 (verified). `vlax-3d-point` needs a Z (pass 0 for 2D work).

**Safearrays** (verified in the console):

| Function | Example / note |
|---|---|
| `(vlax-make-safearray type '(lb . ub) ...)` | `(vlax-make-safearray vlax-vbDouble '(0 . 2))`; two bounds for 2D |
| `(vlax-safearray-fill sa list)` | fills row-major; `(vlax-safearray->list sa)` → `(1.0 2.0 3.0)` |
| `(vlax-safearray-put-element sa idx val)` / `(vlax-safearray-get-element sa idx)` | element index is **0-based**: `(put-element sa 0 9.0)` → `get-element 0` → `9.0` |
| 2D: `(vlax-safearray-put-element s2 0 0 5.0)` | indexes are `sa row col val`; list → `((5.0 0.0) (0.0 0.0))` |
| `(vlax-safearray-type sa)` | type code (5 = vbDouble) |
| `(vlax-safearray-get-dim sa)` | number of dimensions |
| `(vlax-safearray-get-l-bound sa dim)` / `...-u-bound` | **dimension index is 1-based**: `(…-get-l-bound sa 1)` → `0`, `(…-get-u-bound sa 1)` → `2`; index 0 raises `Invalid index` (verified). The functions are `-l-bound`/`-u-bound`, not `-lbound` |

**`vlax-tmatrix`** turns a 4×4 list into the variant matrix used by `vla-transformby`. Rows 1–3 are the 3×3 linear part, row 4 is the translation (row-vector convention, `p' = p × M`: `x' = x*m00 + y*m10 + z*m20 + m30`):

```lisp
;; translate by (10, 20, 30)
(vla-transformby obj (vlax-tmatrix '((1.0 0.0 0.0 0.0) (0.0 1.0 0.0 0.0) (0.0 0.0 1.0 0.0) (10.0 20.0 30.0 1.0))))

;; rotate 90 degrees about Z then move 100 along X
(setq a (/ pi 2))
(vla-transformby obj (vlax-tmatrix (list (list (cos a) (sin a) 0.0 0.0)
                                         (list (- (sin a)) (cos a) 0.0 0.0)
                                         (list 0.0 0.0 1.0 0.0)
                                         (list 100.0 0.0 0.0 1.0))))

;; uniform scale 2 about the origin: (2 0 0 0) (0 2 0 0) (0 0 2 0) (0 0 0 1)
```

Verified: `(vlax-tmatrix '((1.0 0.0 0.0 0.0) (0.0 1.0 0.0 0.0) (0.0 0.0 1.0 0.0) (10.0 20.0 30.0 1.0)))` returns a variant of type 8197 whose unwrapped value is the same 4×4 list.

Simple transforms without matrices: `(vla-move obj fromPt toPt)`, `(vla-rotate obj basePt radians)`, `(vla-scaleentity obj basePt factor)`, `(vla-mirror obj p1 p2)`, `(vla-copy obj)`, `(vla-offset obj dist)` (curves; returns an array of new objects), `(vla-erase obj)` (same as `vla-delete`).

## 9. Reactors (brief)

A reactor is an object that calls your callback when an event fires. Create it, keep the returned reactor object, remove it when done.

| Reactor constructor | Fires on |
|---|---|
| `vlr-command-reactor` | command start/end/cancel/complete (`:vlr-commandWillStart`, `:vlr-commandEnded`, `:vlr-commandCancelled`, `:vlr-commandFailed`) |
| `vlr-editor-reactor` | drawing/editor events (`:vlr-beginSave`, `:vlr-beginClose`, `:vlr-miscellaneous`) |
| `vlr-object-reactor` | modification of specific objects (`:vlr-modified`, `:vlr-erased`); constructor takes an owners list first: `(vlr-object-reactor (list obj) "data" callbacks)` |
| `vlr-acdb-reactor` | entity/object add/delete in the database (`:vlr-objectAppended`, `:vlr-objectErased`) |
| `vlr-docmanager-reactor` | document events — `:vlr-documentCreated`, `:vlr-documentToBeDestroyed`, `:vlr-documentActivated` |
| `vlr-mouse-reactor`, `vlr-sysvar-reactor`, `vlr-deepclone-reactor`, `vlr-xref-reactor`, `vlr-wblock-reactor`, `vlr-undo-reactor`, `vlr-lisp-reactor` | specialised events |

```lisp
(defun my-cmd-cb (reactor cmdname)
  (if (= (strcase cmdname) "LINE")
    (princ "\n[reactor] LINE started")))

(setq *cmd-r* (vlr-command-reactor nil '((:vlr-commandWillStart . my-cmd-cb))))
(vlr-added-p *cmd-r*)        ; T
(vlr-reactors)               ; list of all reactors
(vlr-remove *cmd-r*)         ; detach; frees the object
```

- Reactor functions were verified as `SUBR`s in accoreconsole (`vlr-command-reactor`, `vlr-editor-reactor`, `vlr-reactors`, `vlr-lisp-reactor`); callbacks only make sense in the GUI where events occur.
- Callback signature is `(defun cb (reactor arguments) ...)`; `arguments` is a list (e.g. the command name string).
- Do not run interactive commands from a command reactor — set a flag, use `command-s` (file 17 §14), or `vlr-pers`/`vlr-persp` for persistent reactors stored in the drawing.
- Keep the reactor object in a global (`*cmd-r*`); a local variable that goes out of scope does not remove the reactor, but you lose the handle to remove it.

## 10. Error handling with ActiveX

```lisp
(defun safe-put (obj prop val)
  (setq r (vl-catch-all-apply 'vlax-put-property (list obj prop val)))
  (if (vl-catch-all-error-p r)
    (progn (princ (strcat "\n[VLA] " (vl-catch-all-error-message r))) nil)
    r))

(safe-put line 'NoSuchProperty 1)     ; [VLA] Automation Error. Invalid property name ...
```

- ActiveX failures arrive as LISP errors — catch with `vl-catch-all-apply` around the `vla-*`/`vlax-*` call (returns `#<%catch-all-apply-error%>`; message via `vl-catch-all-error-message`).
- Typical messages: `Automation Error. Failed to get the Document object` (no document in accoreconsole), `bad argument type: VLA-OBJECT nil` (object is `nil` — usually a failed lookup), `Automation Error. Invalid property name` / `Invalid index`.
- Guard lookups: `(if (setq lay (vl-catch-all-apply 'vla-item (list lays "A-WALL"))) ...)`. Note `(vla-object-p …)` does **not** exist (`nil` in 2026, verified) — test with `(vlax-object-released-p obj)` or simply `(if obj ...)`.
- External COM objects: `(vlax-release-object obj)` when finished; `(vlax-object-released-p obj)` tests.
- Flush the display after bulk edits: `(vla-regen doc acAllViewports)` (`acAllViewports` = 1, `acActiveViewport` = 0).

## 11. DCL: dialog control language

A DCL dialog is two files:

- **`griddlg.dcl`** — text description of the dialog (tiles, layout, default values, keys).
- **LISP driver** — loads the DCL, assigns actions, starts the dialog, reads tile values, unloads.

DCL dialogs require the GUI: in accoreconsole the functions exist (`SUBR`) but `load_dialog` returns `-1` and `new_dialog` returns `nil` (verified) — there is no dialog engine.

### 11.1 Minimal DCL file

```dcl
griddlg : dialog {
  label = "Draw grid";
  : edit_box { key = "spacing"; label = "Spacing (mm):"; edit_width = 10; value = "50"; }
  : edit_box { key = "count"; label = "Columns:"; edit_width = 10; value = "5"; }
  : row {
    : button { key = "draw"; label = "Draw"; is_default = true; }
    : button { key = "cancel"; label = "Cancel"; is_cancel = true; }
  }
}
```

Rules: the first identifier is the dialog name used by `new_dialog`; every interactive tile needs a unique `key`; attributes end with `;`; child tiles sit inside `: row { }`, `: column { }`, `: boxed_row { }` or directly in the dialog.

### 11.2 Tiles

| Tile | Purpose / key attributes |
|---|---|
| `dialog` | top-level container (`label`) |
| `row` / `column` / `boxed_row` / `boxed_column` | layout containers (`label` for boxed) |
| `edit_box` | text input (`key`, `label`, `edit_width`, `value`, `limit`) |
| `button` | push button (`key`, `label`, `is_default`, `is_cancel`) |
| `toggle` | checkbox; value `"0"`/`"1"` |
| `radio_button` + `radio_column`/`radio_row` | exclusive choices |
| `list_box` | list of strings (`key`, `height`, `width`, `multiple_select`) |
| `popup_list` | drop-down list |
| `image` / `image_button` | static picture / clickable picture (`key`, `width`, `height`, `color`, `fixed_width`) |
| `text` | static label (`value`, `label`) |
| `spacer` | blank space (`height`, `width`) |
| `slider` | numeric slider (`min_value`, `max_value`, `value`) |
| `tile` | generic base for custom tiles |

### 11.3 LISP ↔ DCL functions

| Function | Purpose |
|---|---|
| `(load_dialog "path/griddlg.dcl")` | load DCL; returns positive handle or `-1` on failure (`-1` in accoreconsole — verified) |
| `(new_dialog "griddlg" dcl_id [action] [screen-pos])` | instantiate the named dialog; returns `T`/`nil` |
| `(action_tile key "expression")` | attach an action string; `$key`, `$value`, `$reason` are substituted at runtime |
| `(set_tile key value)` | set a tile value (string) |
| `(get_tile key)` | read a tile value (string) — valid until `unload_dialog` |
| `(mode_tile key mode)` | 0 = enable, 1 = disable, 2 = set focus, 3 = select text, 4 = highlight image button |
| `(start_dialog)` | show modally; returns the `done_dialog` status |
| `(done_dialog [status])` | close the dialog with a status (default 0; OK = 1) |
| `(unload_dialog dcl_id)` | free the DCL handle |
| `(dimx_tile key)` / `(dimy_tile key)` | tile pixel size (for image tiles) |
| `(start_list key [op] [idx])` / `(add_list s)` / `(end_list)` | fill a `list_box` / `popup_list`; for a `popup_list` use `add_list` entries with tab-separated value/display text |
| `(start_image key)` / `(fill_image x y w h color)` / `(vector_image x1 y1 x2 y2 color)` / `(end_image)` | draw into an `image` / `image_button` tile |

### 11.4 Complete example: DCL + LISP

`C:/tools/griddlg.dcl` — the file above.

```lisp
;; griddlg.lsp  (GUI AutoCAD only; load with (load "C:/tools/griddlg") or APPLOAD)
(defun grid-draw (spacing count / row col x y ms)
  (setq ms (vla-get-modelspace (vla-get-activedocument (vlax-get-acad-object))))
  (setq row 0)
  (while (< row count)
    (setq col 0)
    (while (< col count)
      (setq x (* col spacing)
            y (* row spacing))
      (vla-addcircle ms (vlax-3d-point x y 0) (/ spacing 5.0))
      (setq col (1+ col)))
    (setq row (1+ row)))
  (vla-zoomextents (vlax-get-acad-object))
  (princ (strcat "\n" (itoa (* count count)) " circles drawn."))
  (princ))

(defun c:GRIDDLG (/ dcl_id status sp cnt)
  (vl-load-com)
  (setq dcl_id (load_dialog "C:/tools/griddlg.dcl"))
  (if (< dcl_id 0)
    (princ "\nCannot load C:/tools/griddlg.dcl")
    (progn
      (if (new_dialog "griddlg" dcl_id)
        (progn
          (set_tile "spacing" "50")
          (set_tile "count" "5")
          (action_tile "cancel" "(done_dialog 0)")
          (action_tile "draw" "(done_dialog 1)")
          (setq status (start_dialog))
          ;; tiles are still readable until unload_dialog
          (if (= status 1)
            (setq sp (atof (get_tile "spacing"))
                  cnt (atoi (get_tile "count"))))
          (unload_dialog dcl_id)
          (if (and (= status 1) (> sp 0.0) (> cnt 0))
            (grid-draw sp cnt)))
        (progn (unload_dialog dcl_id)
               (princ "\nDialog definition not found in the DCL file.")))))
  (princ))
```

Flow: `load_dialog` → `new_dialog` → `set_tile`/`action_tile` (before `start_dialog`) → `start_dialog` blocks → user closes → read tiles → `unload_dialog` → act on the status. Common status values: 1 = OK/Draw, 0 = Cancel, 2–9 = custom codes passed to `(done_dialog n)`.

Reading input inside an action string (alternative to reading after `start_dialog`):

```lisp
(action_tile "spacing" "(setq sp (atof $value))")   ; $value = edit_box text (fires on edit commit)
(action_tile "draw" "(done_dialog 1)")              ; for a button $value is "1"
```

### 11.5 DCL gotchas

| Problem | Fix |
|---|---|
| `load_dialog` returns `-1` | File not found / wrong path / bad syntax — or you are in accoreconsole (no dialog engine, verified). Use absolute path with forward slashes. |
| `new_dialog` returns `nil` | Dialog name does not match the first identifier in the DCL, or the DCL failed to parse. |
| `get_tile` returns `nil` or errors | Called after `unload_dialog`, or typo in the key. |
| Controls do nothing | `action_tile` must be set **before** `start_dialog`; keys must match exactly (case-sensitive). |
| `error: quit / exit attempted` | Do not `exit` inside an action string; always return to `start_dialog` via `done_dialog`. |
| List box/popup empty | Fill with `start_list` → `add_list` → `end_list` before `start_dialog` (or in an action). |
| Dialog never appears in scripts | DCL is interactive by nature; for batch work use `getstring`-free command-line options or LISP functions with parameters (file 16). |

## 12. Choosing the right tool

| Task | Best tool | Why |
|---|---|---|
| Create simple entities fast, thousands of them | `entmake` / `entmakex` (file 17) | no command overhead, works in accoreconsole |
| Use existing commands with their options | `vl-cmdf` / `.scr` scripts | exact prompt semantics, verified workflows |
| Modify properties of many existing objects | `entmod` (+`entupd`) or `vlax-for` + `vla-put-*` in GUI | direct database access |
| Complex parametric geometry via AutoCAD | `vl-cmdf` with computed points | reuse built-in commands (OFFSET, FILLET, ARRAY) |
| Bulk creation/editing in GUI with objects as values | VLA (`vla-add*`, `vla-put-*`) | object handles, collections, no prompt strings |
| User prompts / options | DCL dialog or `getkwd`/`getstring` (GUI) | DCL for structured forms, command-line prompts for simple choices |
| Reacting to events | `vlr-*` reactors (GUI) | only place events exist |
| Anything headless | `entmake` + `vl-cmdf` + `ssget "_X"` | ActiveX and DCL are unavailable in accoreconsole (verified) |

## 13. Quick reference

| Category | Functions |
|---|---|
| Entry | `vl-load-com`, `vlax-get-acad-object`, `vlax-get-object`, `vlax-create-object`, `vlax-import-type-library`, `vla-get-activedocument`, `vla-get-modelspace`, `vla-get-paperspace`, `vla-get-blocks`, `vla-get-layers` |
| Creation | `vla-addline vla-addcircle vla-addarc vla-addtext vla-addmtext vla-addpoint vla-addlightweightpolyline vla-addpolyline vla-addellipse vla-addspline vla-insertblock vla-add` |
| Properties | `vlax-get-property vlax-put-property vlax-get vlax-dump-object vlax-property-available-p vlax-method-applicable-p` |
| Invocation | `vlax-invoke vlax-invoke-method vlax-get-property vlax-put-property` |
| Collections | `vlax-for vlax-map-collection vla-get-count vla-item vla-delete` |
| Conversion | `vlax-ename->vla-object vlax-vla-object->ename vla-get-handle handent vlax-erased-p` |
| Variants/arrays | `vlax-make-variant vlax-variant-type vlax-variant-value vlax-variant-change-type vlax-make-safearray vlax-safearray-fill vlax-safearray-put-element vlax-safearray-get-element vlax-safearray->list vlax-safearray-type vlax-safearray-get-dim vlax-safearray-get-l-bound vlax-safearray-get-u-bound vlax-3d-point vlax-tmatrix` |
| Reactors | `vlr-command-reactor vlr-editor-reactor vlr-object-reactor vlr-acdb-reactor vlr-docmanager-reactor vlr-mouse-reactor vlr-sysvar-reactor vlr-deepclone-reactor vlr-pers vlr-persp vlr-added-p vlr-remove vlr-reactors` |
| DCL | `load_dialog new_dialog action_tile set_tile get_tile mode_tile start_dialog done_dialog unload_dialog dimx_tile dimy_tile start_list add_list end_list start_image fill_image vector_image end_image` |
