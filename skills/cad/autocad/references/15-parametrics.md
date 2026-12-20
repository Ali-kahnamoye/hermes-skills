# Parametric drawing and constraints (PARAMETRIC ribbon tab)

Constraints make geometry **procedural**: geometric constraints keep relationships (parallel, perpendicular,
tangent, coincident…), dimensional constraints drive sizes (with names and expressions), and the Parameters Manager
lists them all. In AutoCAD 2026 the ribbon tab is **Parametric** with panels: Geometric, Dimensional, Manage.

## 1. Commands

| Command | Alias | What it does |
|---|---|---|
| `GEOMCONSTRAINT` | `GC*` family | Applies a geometric constraint to one or more objects. Options: `Autoconstrain`, `Coincident`, `Collinear`, `Concentric`, `Fix`, `Parallel`, `Perpendicular`, `Horizontal`, `Vertical`, `Tangent`, `Smooth`, `Symmetric`, `Equal`, `Converge`?/`Equal`? |
| Direct aliases | `GCHORIZONTAL`, `GCVERTICAL`, `GCPERPENDICULAR`, `GCPARALLEL`, `GCTANGENT`, `GCSMOOTH`, `GCCONCENTRIC`, `GCCOLLINEAR`, `GCCONCIDENT`, `GCFIX`, `GCSYMMETRIC`, `GCEQUAL`, `GCAUTOCONSTRAIN`? | same as GEOMCONSTRAINT options (use `data/commands.tsv` for the full list) |
| `DIMCONSTRAINT` (`DCON`) | | Applies a dimensional constraint: `Linear`, `Aligned`, `Angular`, `Radial`, `Diameter`, `Perpendicular`?, `Parallel`? — the prompt options: `Linear/Aligned/Angular/Radial/Diameter/Perpendicular` — plus rename/expression editing |
| `AUTOCONSTRAIN` (`AUTOC`) | | Applies constraints automatically to selected objects (settings dialog: which constraint types, tolerance) |
| `CONSTRAINTBAR` (`CBAR`) | | Shows/hides the constraint bars (the small icons next to constrained geometry); `-CONSTRAINTBAR`? check; `CONSTRAINTBARMODE` sysvar controls display |
| `DELCONSTRAINT` (`DELCON`) | | Removes all constraints from selected objects |
| `PARAMETERS` (`PAR`) | | Opens the **Parameters Manager** palette: lists dimensional constraints & parameters, lets you edit names, values, formulas, and user parameters |
| `PARAMETER`? | | (older) – use PARAMETERS |
| `-PARAMETERS` | | command-line variant (check console flag) |
| `CONSTRAINTSETTINGS`? | | settings (see `data/commands.tsv` for exact names like `CONSTRAINTSOLVEMODE` sysvar) |
| `CONSTRAINTBAR` | | as above |
| `DELCONSTRAINT` | | as above |

Sysvars: `CONSTRAINTBARMODE` (default 4095 = show all bars), `CONSTRAINTNAMEFORMAT` (0/1/2 naming `d1`…),
`CONSTRAINTRELAX` (read-only, 0 = rigid), `CONSTRAINTSOLVEMODE` (1 = allow solve), `PARAMETERSCONVERSION`?,
`CONSTRAINTICON`? — see `data/sysvars.tsv` filtered with `--sysvar CONSTRAINT`.

## 2. Geometric constraints (GC*)

| Constraint | Effect | Example |
|---|---|---|
| Coincident (`GCCONCIDENT`) | holds a point of one object on another | line endpoint on a circle |
| Collinear | two lines lie on the same infinite line | |
| Concentric | circles/arcs/ellipses share a centre | |
| Fix (`GCFIX`) | pins a point/object in place | lock the origin point first! |
| Parallel | two lines parallel | |
| Perpendicular | two lines at 90° | |
| Horizontal / Vertical | line horizontal / vertical | |
| Tangent | line/arc/circle tangent | |
| Smooth | spline continuity (G1?) between a spline and other objects | |
| Symmetric | two objects symmetric about a line | |
| Equal | equal length/radius | |

**Workflow**: draw rough geometry → apply `FIX` to one anchor → apply relation constraints → apply dimensional
constraints → verify by changing a dimension in PARAMETERS (geometry must adapt).

**AutoConstrain** (`AUTOCONSTRAIN`/`AUTOC`): picks a set of constraints automatically. In the dialog you choose
priority (which types first), tolerance and whether to apply to selected objects only. Good starting point, then
delete what you don't want.

**Constraint bars**: small icons displayed next to geometry (click to edit/hide); toggle with `CONSTRAINTBAR`
(show/hide all or per selection) and `CONSTRAINTBARMODE` (bitmask: 1 dims? — default 4095 all). Use `CBAR` →
`Hide all` before plotting, or set `CONSTRAINTBARMODE` to 0 for the final drawing.

## 3. Dimensional constraints (DCON)

`DIMCONSTRAINT` prompts: pick the option (`Linear`, `Aligned`, `Angular`, `Radial`, `Diameter`, `Perpendicular`?,
`Parallel`?) then pick objects/points and the dimension line location, then the expression/value prompt.

- Value entry accepts numbers **and formulas**: `50`, `d1/2`, `=d2*2+5`, `pi*d3/4`. Named references use the
  constraint name (`d1`, `d2`…). Rename through PARAMETERS for meaningful names (`Length`, `Width`).
- The measurement shows with the constraint glyph `fx:` (e.g. `fx: Width = 120`); reference dimensions are `fx:` too
  but read-only? Reference constraint (in parentheses) is displayed only.
- The expression set is the AutoLISP-ish **parameters & expressions** subset: `+ - * / ^`, `sin cos tan asin acos
  atan`, `sqrt`, `abs`, `round`, `trunc`, `exp`, `log`, `pi`, `d2` references, unitless numbers.
- If you edit a driven value or drag grips, the solver adapts dependent geometry; over-constrained systems are
  flagged in red / the `CONSTRAINTRELAX`/`CONSTRAINTSOLVEMODE` settings govern relaxing.

**Parameters Manager (`PARAMETERS`)**: columns Name, Expression, Value, Type (numeric/string/boolean), and for user
parameters you can add arbitrary variables (`+` button) referenced by constraint expressions.

## 4. Constraints in dynamic blocks (Block Editor)

Inside `BEDIT` the *Block Authoring Palettes* → **Block Editor – Geometric / Dimensional** tabs give the same
constraints for block definitions; parametric blocks use constraint parameters instead of BPARAMETER actions
(the two systems are different: **dynamic block parameters** = BPARAMETER/BACTION, **constraint parameters** =
DIMCONSTRAINT inside the block). You can mix: e.g. a visibility parameter plus geometric constraints.

## 5. Practical recipes

**Rectangle that keeps its aspect** (classic exercise):
1. `RECTANG 0,0 200,100`
2. `GCCONCIDENT`? no — use `GEOMCONSTRAINT H` on bottom & top lines, `V` on sides (or `AUTOCONSTRAINT`).
3. `GCFIX` bottom-left corner point.
4. `DIMCONSTRAINT L` bottom edge → 200; `DIMCONSTRAINT L` left edge → 100.
5. `PARAMETERS` → rename `d1`→`W`, `d2`→`H`; set `H = W/2` → rectangle follows whenever `W` changes.

**Hole at centre of plate**: `GCCONCIDENT` centre of circle to midpoint constraint? (use `GCCONCIDENT` with a
midpoint snap or a construction line). Use `GCSYMMETRIC` for symmetric features about a centre line.

**Common pitfalls**
- Over-constraining: solver says conflicting constraints → delete the last conflicting one (`DELCONSTRAINT` clears all;
  right-click a constraint bar → Delete).
- Forgot `FIX`: geometry jumps when dimensioning → fix one vertex (and one rotation) first.
- Constraints with object snaps can pick the wrong point — zoom in and enable only needed osnaps.
- `CONSTRAINTBARMODE` left on 4095 pollutes plots → hide bars before plotting.
- Copying constrained geometry copies constraints; `DELCONSTRAINT` after paste when you don't want them.

## 6. Console notes

In `accoreconsole` the constraint commands exist (`GC*`, `AUTOCONSTRAIN`? check `console` column in
`data/commands.tsv`) — they need selection sets/points passed via LISP `vl-cmdf`. `PARAMETERS` opens a palette
(GUI only); use `-PARAMETERS` or `setvar "CONSTRAINTNAMEFORMAT"`/ActiveX `getpropertyvalue` to inspect.
