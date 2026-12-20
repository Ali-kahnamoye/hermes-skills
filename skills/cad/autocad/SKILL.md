---
name: autocad
description: "Use when working with AutoCAD drawings, DXF, or AutoLISP."
version: 1.2.0
author: Hermes Agent
license: MIT
platforms: [windows, macos, linux]
metadata:
  hermes:
    tags: [autocad, cad, drafting, dxf, autolisp, 3d-modeling, plotting, manufacturing]
    source: AutoCAD 2026 (R25.1) installed at E:/AutoCAD 2026 + its CUIX/PGP/PAT/LIN/SHX data + verified accoreconsole probes (2026-12-18); second pass same day - 14 learning-site survey, 3,795-project catalog, anatomy of 174 real DWGs, verified 26-solid gear-pump assembly
    related_skills: [blender-video-editing, headless-3d-cad-tools, solidtorial-24-lessons]
---

# AutoCAD 2026 (R25.1) — complete working reference

AutoCAD is Autodesk's 2D drafting and 3D solid-modelling CAD. Everything is reachable from the command line:
type a command (or its alias), answer the prompts, or type the bracketed option keyword. The skill is built
from the real AutoCAD 2026 installation on this host (CUIX ribbon/menu data, acad.pgp, acad*.pat/.lin, fonts,
templates) plus 1,038 system variables and headless `accoreconsole` verification of the core workflows.

## When to use

- The user asks for anything AutoCAD: a drawing, a command, a prompt sequence, a script/LISP routine, a DXF entity,
  a dimension/plot problem, a block/attribute/xref workflow, 3D solids, plotting to PDF, layer standards.
- You must write or debug AutoLISP, `.scr` scripts, `accoreconsole` batch jobs, DXF group codes, or system variables.
- You need to know what a command does or which alias maps to what (`L`→LINE …).

Do **not** use for Revit, Civil 3D, Inventor or Fusion 360 specifics (those are vertical products; core AutoCAD
commands still apply). For Blender video editing use its own skill.

## First moves

1. **Look it up, don't guess**: `python C:/Users/<user>/AppData/Local/hermes/skills/cad/autocad/scripts/acad_lookup.py <word>`
   searches the 996-command catalogue, 1,038 system variables and 412 aliases offline. Add `--sysvar` or `--cmd`
   to filter; `--json` to script it.
2. **Read the matching reference** (table at the bottom) before writing a prompt sequence — each one lists exact prompts.
3. **Verify headless on this host** (AutoCAD 2026 is installed at `E:/AutoCAD 2026/`):
   ```
   E:/AutoCAD 2026/accoreconsole.exe /i "E:/AutoCAD 2026/UserDataCache/en-us/Template/acadiso.dwt" /s C:/work/run.scr /l en-US
   ```
   The `.scr` must start with `(setvar "SECURELOAD" 0)` before `(load "C:/.../file.lsp")`. Console output is
   UTF-16LE — decode with `iconv -f UTF-16LE -t UTF-8`. `scripts/run_console.py` wraps all of this (timeouts,
   decoding, LISP loading). Ready `.lsp` examples: `scripts/examples/wf1_floorplan.lsp`, `wf2_layout_plot.lsp`, `wf3_solids.lsp`, and the heavy-3D pair `wf4_gear_pump.lsp` + `wf4_sheet.lsp` (26-solid gear pump + A3 sheet).
4. **In the GUI**: `E:/AutoCAD 2026/acad.exe` (ribbon UI, palettes, Plot dialog, Block Editor, Sheet Set Manager).

## Mental model — the truths that make everything else obvious

1. **One database, two spaces**: model space (1:1 real-world units) and paper space (layout sheets, mm/inches).
   `TILEMODE 1` = model tab; `TILEMODE 0` = active layout; `CTAB` names the current tab.
2. **Layers carry defaults; properties are ByLayer**: color, linetype, lineweight, transparency, plot on/off,
   freeze, lock → `LAYER` / `-LAYER` (scriptable) ; `LAYERSTATE`, `LAYMRG`, `LAYDEL`, `LAYOFF`, `LAYISO`, `LAYFRZ`.
3. **Everything is an object with DXF codes** (`entget`): (0 . "LINE"), (8 . layer), (10 11) points, (62 . color)…
   Objects: basic geometry, annotation (TEXT, MTEXT, DIMENSION, LEADER, MULTILEADER, TABLE, TOLERANCE), blocks
   (INSERT/ATTRIB), hatches, references (XREF, IMAGE, PDFUNDERLAY), solids/surfaces/meshes, containers (BLOCK_RECORD,
   LAYOUT, DICTIONARY) → `references/04-objects-and-dxf.md`, raw dumps in `data/entity_dxf_dump.txt`.
4. **Exact input beats eyeballing**: object snaps (OSNAP), polar tracking, ORTHO, dynamic input, relative coordinates
   (`@dx,dy`), polar (`@dist<angle`), direct distance. In scripts set `OSMODE 0` and `DYNMODE 0`.
5. **Blocks are definitions + references**: `-BLOCK name basepoint <selection>` defines (and consumes) objects,
   `-INSERT name point X Y angle [attrib]` places them. Attributes = ATTDEF inside the block → ATTRIB on each INSERT.
   `BEDIT` edits definitions; dynamic blocks add parameters/actions; `BCONVERT`/`BSEARCH` make "smart blocks" (2025+).
6. **Annotation scale**: either annotative objects (`ANNOAUTOSCALE`, scales added per object, `CANNOSCALE`) or the old
   way: `DIMSCALE`/`TEXT` height multiplied for plot scale. Pick one per drawing and stick to it.
7. **Layouts + viewports + page setup + plot style table = plotted sheet**: `MVIEW` window, `MSPACE`→`ZOOM 1:50XP`→`PSPACE`,
   `PAGESETUP` / `-PLOT`, CTB/STB (`monochrome.ctb`, `acad.ctb`, `Grayscale.ctb`…). Verified PDF chain in `references/11-layouts-viewports-plot.md`.
8. **XREFs stay linked, blocks embed**: `XATTACH`/`XREF`, `XCLIP`, `BIND`/`INSERT` (bind converts xref → block).
   Underlays: PDFIMPORT, PDFATTACH, IMAGEATTACH, DWFATTACH, DGNATTACH.
9. **3D = primitives + booleans + sweeps**: BOX/CYLINDER/CONE/SPHERE/WEDGE/TORUS/PYRAMID/POLYSOLID, EXTRUDE, REVOLVE,
   LOFT, SWEEP, PRESSPULL, then UNION/SUBTRACT/INTERSECT, SOLIDEDIT (faces/edges/body), SLICE, SECTION, view styles.
   `EXTRUDE`/`LOFT` need closed profiles (2D points); `ELEVATION` sets the Z of new 2D geometry.
10. **Everything scriptable**: `.scr` files (one command per line, space = Enter, blank line = Enter), AutoLISP
    `(command ...)` / `(vl-cmdf ...)`, ActiveX `vlax-*`, action recorder macros, CUIx menus, DCL dialogs.
11. **Heavy assemblies are one layer per part + measured checks**: build each part as plain 3DSOLIDs on a `P-*`
    layer, verify volumes/mass and pairwise interference by copy+INTERSECT+MASSPROP, then lay out an A3 sheet
    with viewports (recipe + console quirks in `references/35-heavy-3d-assembly-playbook.md`).

## Golden rules for scripts / batch (learned by verification)

- Set `FILEDIA 0`, `CMDDIA 0`, `ATTDIA 0`, `ATTREQ 0|1`, `OSMODE 0`, `DYNMODE 0`, `CMDECHO 0` at the top.
- Use `-` command-line variants (`-LAYER`, `-HATCH`, `-BLOCK`, `-INSERT`, `-ATTDEF`, `-MTEXT`, `-TEXT`, `-PLOT`, `-DIMSTYLE`).
- `vl-cmdf` returns `T` when every prompt was consumed, `nil` on failure — log it per step like `scripts/examples/wf1_floorplan.lsp`.
- Wait for the real prompt: e.g. `-LINETYPE _L CENTER,DASHED "" ""` needs **two** Enters (file-search prompt + exit);
  `RAY` needs an extra Enter; `DIMCONTINUE` ends with two Enters; `-ATTDEF` begins with an Enter (accept `<done>`).
- `SAVEAS` with FILEDIA 0: `(vl-cmdf "_.SAVEAS" "2018" "C:/out/x.dwg")`; delete the old file first or answer the replace prompt.
- `-PLOT` verified chain: `-PLOT Y SHEET-A4 DWG To PDF.pc3 "ISO A4 (210.00 x 297.00 MM)" M L N L 1:1 0,0 Y monochrome.ctb Y N N N <file.pdf> Y Y`.
- `accoreconsole` has no point-pick: pass selection sets (LISP), entity names or `L`/`ALL` strings — and
  `DIMDIAMETER`/`DIMRADIUS`/`DIMCENTER` cannot pick their arc/circle there (draw them in the GUI or `entmake`).
  2D-only commands (PLINE, CIRCLE, RECTANG…) reject `x,y,z` — give `x,y` and use `ELEVATION` for Z.
- Add `-` or `_` before English keywords in localized AutoCAD (`_W` etc.).
- **`COPYMODE 1`** before any scripted COPY — the default 0 keeps COPY in multiple mode and swallows the next command.
- **No ActiveX in `accoreconsole`** (`vlax-ename->vla-object` → nil, `getpropertyvalue` missing): get volumes from
  `(vl-cmdf "_.MASSPROP" ss "" "_Y" "file.mpr")` and parse the `Volume:` line.
- **Headless interference test**: COPY both solids far away → `(vl-cmdf "_.INTERSECT" ssA ssB "")` → result volume via
  MASSPROP. `INTERSECT` keeps the first ename when a solid results; when disjoint it deletes both (null solid → 0).
  Always run a negative control (a pin through a part must report a positive volume).
- **Viewports in scripts**: after `MSPACE` force `(setvar "CVPORT" id)` (console may enter the wrong viewport); console
  `ZOOM` has no Center option and `nXP` is *relative* (`new_viewh = old / n`); `-PAN` displacement = −(centre shift);
  paper `ZOOM _W` onto a new viewport before `MSPACE`.
- **`-PLOT` a layout**: printable area of ISO A3 is 410×263 mm starting at (+5, +16.8) → pass offset `-5,-17` so paper
  coordinates stay 1:1. Paper-space geometry/text is exact, but shaded/solid viewport content plots a few % off the
  stored view height in the console → verify with a known length before claiming a scale (label NTS otherwise).
- **`-TEXT` inherits the last justification**: always pass `"_J" "_L"` (or `_MC`) explicitly.
- **Relative `-XREF` attaches resolve against the process CWD**, not the seed drawing's folder: `(command "_.-XREF" "_A" "ARC_3D.dwg" "0,0" "1" "1" "0")` fails with `"ARC_3D.dwg" cannot be found` + `*Invalid*` when `accoreconsole /i blank.dxf /s ...` was launched from another directory (exit still 0, so the build silently produces no master). Launch the console with its working directory set to the folder that holds the XREF DWGs (`subprocess.Popen([EXE, "/i", seed, "/s", scr, "/l", "en-US"], cwd=dwg_dir)`); then relative names resolve and are saved as bare file names, keeping the master DWG portable. Attach every discipline from that one cwd and verify with `XREF_INSERTS` count + `Total Xref(s)` + `AUDIT` from the final folder.
- `MVIEW "_SH" "_W" vp ""` sets per-viewport shade plot; `MVIEW "_L" "_ON" vp ""` locks (DXF 90 bit 16384).
- `layoutlist` is not defined in accoreconsole — iterate layouts with `-LAYOUT _S` / CTAB.

## Reference map

| File | What it covers |
|---|---|
| references/00-index.md | Map of every file + how to navigate this skill |
| references/01-interface-input-coords.md | UI, command line, dynamic input, coordinates, UCS, snaps, tracking, selection methods, shortcuts |
| references/02-draw.md | Every 2D draw command (LINE→HELIX, hatch, boundary, region, wipeout) with prompts |
| references/03-modify.md | Every edit command (MOVE→OVERKILL, arrays, fillets, PEDIT, align) |
| references/04-objects-and-dxf.md | All object types + DXF group codes + entget/entmake/entmod + verified dumps |
| references/05-inquiry.md | DIST, AREA, MEASUREGEOM, LIST, MASSPROP, COUNT, ID, STATUS, TIME … |
| references/06-layers-properties.md | Layers, linetypes, lineweight, transparency, layer states/tools, MATCHPROP, properties |
| references/07-blocks-attributes.md | Blocks, attributes, WBLOCK, block editor, dynamic blocks (parameters/actions/states), smart blocks |
| references/08-text-fields-tables.md | TEXT, MTEXT, MTEXT formatting codes, STYLE, fields, tables, spell, FIND |
| references/09-dimensions-leaders.md | All dimension commands, DIMSTYLE variables, dim text codes, leaders/MLEADER, tolerance |
| references/10-hatch-boundary.md | HATCH/GRADIENT/BOUNDARY/REGION/WIPEOUT/REVCLOUD, pattern list, hatch sysvars & fixes |
| references/11-layouts-viewports-plot.md | Layouts, viewports, scales, page setups, CTB/STB, PDF/DWF, PUBLISH, Sheet Set Manager |
| references/12-xrefs-underlays.md | XREF/ATTACH/CLIP/BIND/REFEDIT + PDF/IMAGE/DWF/DGN underlays, PDFIMPORT |
| references/13-3d-modeling.md | 3D UCS, primitives, EXTRUDE/REVOLVE/LOFT/SWEEP/PRESSPULL, booleans, SOLIDEDIT, SLICE, SECTION, surfaces, meshes |
| references/14-rendering-visualization.md | Visual styles, materials, lights, sun, cameras, RENDER, navigation, viewbase drawings |
| references/15-parametrics.md | Geometric/dimensional constraints, parameters, expressions, block authoring constraints |
| references/16-automation-scripts-macros.md | .scr scripts, command-line switches, accoreconsole, action recorder, macros, batch tricks |
| references/17-autolisp-reference.md | AutoLISP language, lists/strings/math/geometry, entity & selection functions, vl-*, error handling, reactors |
| references/18-vla-and-dcl.md | ActiveX (vl-load-com, vlax-*), VLA objects, DCL dialogs, reg/app data |
| references/19-customization-cui-pgp.md | acad.pgp aliases, CUIx/menus/toolbars/workspaces, linetype & hatch custom defs, fonts, templates, profiles |
| references/20-data-exchange-files.md | DWG/DXF versions, DXF codes & structure, import/export, DATAEXTRACTION, ATTEXT, ETRANSMIT, AUDIT/PURGE, DWGPROPS |
| references/21-workflows-2d.md | Verified step-by-step projects: metric floor plan, layout+PDF, template, dimstyle, block library, xrefs, sheets |
| references/22-workflows-3d.md | Verified 3D solid workflow + rendering and viewbase projects |
| references/23-troubleshooting.md | Symptom → cause → fix table (hatch, scale, missing fonts, plot issues, crash recovery …) |
| references/24-express-tools.md | Express Tools commands (text, dimension, layer, block, xdata, selection, draw) |
| references/25-glossary-en.md | English terminology glossary |
| references/26-glossary-fa.md | Persian (فارسی) glossary of CAD/AutoCAD terms |
| references/27-sysvars-key.md | Curated important system variables with values & scripting notes |
| references/28-command-reference-a-h.md / 29-command-reference-i-p.md / 30-command-reference-q-z.md | Full alphabetical catalogue (996 commands: description, alias, category, scripting rating, console flag) |
| references/31-commands-by-category.md | Same commands grouped by ribbon panel / menu area |
| references/32-sources-and-limits.md | Sources, version facts, what was verified, what is GUI-only/LT/vertical-specific |
| references/33-learning-path-fa.md | Persian learning roadmap (6-hour plan, module map, mastery checklist) |
| references/34-headless-project-pipeline.md | Verified headless pipeline: ezdxf → accoreconsole DWG → batch -PLOT PDF → 3D solids via LISP; pitfalls (SAVEAS replace hang, -LAYER wildcards, shade `_H` drops 3D polylines, IMAGE not plotted, BlockLayout truthiness) |
| references/35-heavy-3d-assembly-playbook.md | Heavy 3D assembly playbook: gear pump verified demo, involute gear generator, fasteners/keys/fits, interference test, mass, A3 sheet recipe, console quirks |
| references/36-project-corpus-and-dataset.md | The 14 learning sites, 3,795-record project catalog, measured anatomy of 174 real DWGs, project-record grammar, licences, dataset at E:/auto cad ai |
| references/37-learning-vault-and-headless-tools.md | 2026-12-19: training vault at E:/AutoCAD 2026/_learning (480 Solidtorial files, 150 DP blocks, drills), headless tool chain (ODA, CadQuery, FreeCAD, OpenSCAD, Blender) + new skills solidtorial-24-lessons & headless-3d-cad-tools |

## Data files (machine-readable)

- `data/commands.tsv` — 996 rows: command, name, description, category, aliases, scriptable, hyphen_variant, status, notes, console
- `data/sysvars.tsv` — 1,038 sysvars: name, default, readonly, description, type, script, since, notes
- `data/aliases.tsv` (412), `data/synonyms.tsv` (84), `data/hatch_patterns.tsv`, `data/linetypes.tsv`,
  `data/accelerators.tsv` (keyboard), `data/doubleclick.tsv`, `data/mouse.tsv`, `data/fonts.txt`, `data/templates.txt`, `data/plotstyles.txt`
- `data/entity_dxf_dump.txt` — real entget dumps of 30+ entity types and table records
- `scripts/acad_anatomy.py` + `scripts/anatomy_dump.lsp` — batch-measure the anatomy of any DWG folder in accoreconsole
- `scripts/examples/wf4_gear_pump.lsp`, `wf4_sheet.lsp`, `nc_interf_control.lsp` — the verified heavy-3D assembly + sheet + negative controls
- `data/tmpl_acadiso.dwt.txt`, `data/tmpl_acad.dwt.txt` — default template contents

## Sources

Built 2026-12-18 from the installed AutoCAD 2026 (CUIX `MenuGroup.cui`/`RibbonRoot.cui`/`PopMenuRoot.cui`/`AcceleratorRoot.cui`,
`acad.pgp`, `acadiso.pat`, `acadiso.lin`, templates, fonts) → 996-command catalogue with Autodesk's own UI names and
one-line help; the 2026-updated 74mph FAQ tables (commands & system variables, scripting ratings); 3 full-length
book texts (Kendrol Philip *AutoCAD Beginner's Guide to 2D & 3D Drawings*; George Omura *Mastering AutoCAD 2010*;
*AutoCAD 2000 User's Guide*); Wikipedia; and live `accoreconsole` probes. Details + caveats: `references/32-sources-and-limits.md`.

**Second pass (2026-12-18, v1.1.0):** 14 AutoCAD learning sources surveyed (`Dataset_Index/reports/source_survey.md`),
3,795 projects catalogued, 174 real DWG files opened and measured in AutoCAD 2026 (`anatomy_summary.md`), numikel
`cad-drawings` evaluated, and a heavy 3D project solved end-to-end (gear pump: `scripts/examples/wf4_gear_pump.lsp` +
`wf4_sheet.lsp`, evidence under `E:/auto cad ai/01_Mechanical/Gear_Pump_Assembly_3D/`).

**Third pass (2026-12-19, v1.2.0):** learning vault built at `E:/AutoCAD 2026/_learning/` (24 Solidtorial lessons = 480 files, 150 Draftsperson blocks, LearnMech, AutoCADPortfolio; harvest scripts re-runnable), two verified headless drills (SL-006, SL-008), and five headless 3D tools installed on E: (OpenSCAD, FreeCAD, CadQuery venv, ODA File Converter, Blender) — details in `references/37-learning-vault-and-headless-tools.md`; companion skills `solidtorial-24-lessons` and `headless-3d-cad-tools`.
